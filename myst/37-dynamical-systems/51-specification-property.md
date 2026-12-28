(sec-specification-property)=
# The specification property

A map has the specification property if any finite list of pieces of orbits can be followed, one piece after the other, by a single orbit,
up to a given error and with interruptions whose length is controlled by this error alone. This length does not depend on the number of the
pieces, on their lengths, or on the points at which they begin. In the weak form of the property the interruptions have a bounded length. In
the strong form their length can be prescribed, as long as it is not below a certain bound.

For example, the shift of the sequences of zeros and ones has the strong property. Two sequences are close to each other if they begin with
the same long word. So one can follow given pieces of orbits by writing the corresponding words one after the other. For an irrational
rotation of the circle, on the other hand, one has to wait until the orbit comes near to the beginning of the next piece. The time of
waiting is bounded, but it cannot be prescribed. So such a rotation has the weak property, but not the strong one.

This page contains, as its main results, the transitivity and the mixing of maps with the weak and the strong property
({prf:ref}`thm-specification-and-transitivity` and {prf:ref}`thm-strong-specification-and-mixing`); the fact that both properties are passed
on to factors ({prf:ref}`thm-specification-of-factors`); the positive topological entropy of the maps with the strong property on spaces
with at least two points ({prf:ref}`thm-specification-and-entropy`); and the characterisation of the topological Markov shifts over finite
alphabets that have the weak or the strong property ({prf:ref}`thm-specification-of-markov-shifts`).

It also contains the definition for maps ({prf:ref}`def-specification-property`) and the equivalent form with prescribed interruptions
({prf:ref}`prop-specification-with-prescribed-gaps`); the surjectivity of continuous maps of compact spaces that have the weak property
({prf:ref}`cor-weak-specification-and-surjectivity`); the independence of the metric on compact spaces
({prf:ref}`cor-specification-on-compact-spaces`); iterates and products ({prf:ref}`prop-specification-of-iterates-and-products`); full
shifts over arbitrary alphabets ({prf:ref}`prop-specification-of-one-sided-full-shifts`); isometries
({prf:ref}`prop-specification-of-isometries`); examples ({prf:ref}`ex-exchange-of-two-points` and {prf:ref}`ex-specification-property`); and
the corresponding definition for flows ({prf:ref}`def-specification-of-flows`) with its first consequences
({prf:ref}`thm-consequences-of-specification-for-flows`), the passage from long pieces of orbits to arbitrary ones
({prf:ref}`prop-specification-from-long-segments` and {prf:ref}`cor-weak-specification-from-long-segments`), and an example
({prf:ref}`ex-specification-of-flows`).

**Conventions.** $\mathbb{N}=\{0,1,2,\dots\}$. For a map $T$ of a set into itself $T^0$ is the identity, and $T^{n+1}=T\circ T^n$. Metric
spaces need not be compact, and maps need not be continuous unless this is said. Compact spaces are Hausdorff spaces. The circle
$\mathbb{R}/\mathbb{Z}$ carries the metric $d(x+\mathbb{Z},y+\mathbb{Z})=\min_{k\in\mathbb{Z}}|x-y+k|$. Full shifts and the shift $\sigma$
are those of [](#sec-subshifts), and topological Markov shifts are those of [](#sec-subshifts-of-finite-type).

(sec-specification-of-maps)=
## Weak and strong specification

A piece of an orbit is given by its first point and its length. A finite list of such pieces is followed by one point if the orbit of this
point runs first along the first piece, then, after a gap, along the second one, and so on.

:::{prf:definition} Weak and strong specification
:label: def-specification-property

Let $T\colon X\to X$ be a map of a nonempty metric space $X$. An *orbit segment* of $T$ is a pair $(x,n)\in X\times\mathbb{N}$. The number
$n$ is its *length*. Let $(x_1,n_1),\dots,(x_k,n_k)$ with $k\geq1$ be a list of orbit segments, let $g_1,\dots,g_{k-1}\in\mathbb{N}$, and
let $\varepsilon>0$. Put

$$
s_1=0\qquad\text{and}\qquad s_{i+1}=s_i+n_i+g_i\quad(1\leq i<k).
$$

A point $y\in X$ *$\varepsilon$-shadows* the list with the *gaps* $g_1,\dots,g_{k-1}$ if

$$
d(T^{s_i+j}(y),T^j(x_i))<\varepsilon\qquad\text{for }1\leq i\leq k\text{ and }0\leq j<n_i.
$$

- (a) The map $T$ has *weak specification* if for every $\varepsilon>0$ there is $\tau\in\mathbb{N}$ such that for every list of orbit
  segments there are gaps $g_i\leq\tau$ and a point that $\varepsilon$-shadows the list with these gaps.
- (b) The map $T$ has *strong specification* if for every $\varepsilon>0$ there is $\tau\in\mathbb{N}$ such that for every list of orbit
  segments there is a point that $\varepsilon$-shadows the list with the gaps $g_1=\dots=g_{k-1}=\tau$.
:::

The number $s_i$ is the time at which the orbit of $y$ begins to follow the segment number $i$. A segment of length $0$ imposes no
condition. Strong specification implies weak specification, with the same number $\tau$.

The names do not have the same meaning everywhere. The specification property often means the property in
{prf:ref}`prop-specification-with-prescribed-gaps`, or this property together with the requirement that the point $y$ can be chosen
periodic. Weak specification also denotes a condition in which the necessary gaps may grow slowly with the lengths of the segments, and, for
actions of groups, a condition that corresponds to the strong form of this page. Moreover, for strong specification one sometimes requires
$d(T^n(y),T^n(x_i))<\varepsilon$ for $s_i\leq n<s_i+n_i$. For a surjective map this gives the same property, because one passes from one
form to the other by replacing $x_i$ by $T^{s_i}(x_i)$ or by a point $z$ with $T^{s_i}(z)=x_i$. A constant map of a space with two points
has the property in this second form, but by {prf:ref}`cor-weak-specification-and-surjectivity` it does not even have weak specification.

In the strong form all gaps can be prescribed, as long as they are not too short.

:::{prf:proposition} Prescribed gaps
:label: prop-specification-with-prescribed-gaps

Let $T\colon X\to X$ be a map of a nonempty metric space, let $\varepsilon>0$, and let $\tau\in\mathbb{N}$. The following are equivalent:

- (a) every list of orbit segments of $T$ is $\varepsilon$-shadowed by a point with all gaps equal to $\tau$;
- (b) for every list $(x_1,n_1),\dots,(x_k,n_k)$ of orbit segments of $T$ and all numbers $g_1,\dots,g_{k-1}\geq\tau$ there is a point that
  $\varepsilon$-shadows the list with the gaps $g_1,\dots,g_{k-1}$.
:::

:::{prf:proof}
Clearly (b) implies (a). Let (a) hold, and let segments and gaps be given as in (b). By (a) there is a point $y$ that $\varepsilon$-shadows
the list of the segments $(x_i,n_i+g_i-\tau)$ for $i<k$ and $(x_k,n_k)$ with all gaps equal to $\tau$. These segments begin at the same
times as those of the given list with the gaps $g_i$, and they contain the given segments. So $y$ $\varepsilon$-shadows the given list with
the gaps $g_i$.
:::

If a list consists of two segments of length $1$, then a point that shadows it begins near one given point and later comes near to another
one. So with weak specification some orbit leads from any given nonempty open set into any other one, and with strong specification this
happens at every sufficiently late time.

:::{prf:theorem} Weak specification and transitivity
:label: thm-specification-and-transitivity

Let $T\colon X\to X$ be a map of a nonempty metric space with weak specification. For all nonempty open sets $U,V\subseteq X$ there are
$n\geq1$ and $y\in U$ with $T^n(y)\in V$. In particular the action $(n,x)\mapsto T^n(x)$ of the monoid $\mathbb{N}$ on $X$ is topologically
transitive.
:::

:::{prf:proof}
Choose $u\in U$, $v\in V$, and $\varepsilon>0$ such that $U$ and $V$ contain the open balls with the radius $\varepsilon$ and the centres
$u$ and $v$. By weak specification the list $(u,1),(v,1)$ is $\varepsilon$-shadowed by a point $y$ with some gap $g$. So
$d(y,u)<\varepsilon$ and $d(T^{1+g}(y),v)<\varepsilon$. Hence $y\in U$ and $T^{1+g}(y)\in V$.
:::

:::{prf:corollary} Surjectivity
:label: cor-weak-specification-and-surjectivity

Let $T\colon X\to X$ be a map of a nonempty metric space with weak specification. Then $T(X)$ is dense in $X$. If $X$ is compact and $T$ is
continuous, then $T$ is surjective.
:::

:::{prf:proof}
Let $V\subseteq X$ be a nonempty open set. By {prf:ref}`thm-specification-and-transitivity` for $U=X$ there are $n\geq1$ and $y\in X$ with
$T(T^{n-1}(y))=T^n(y)\in V$. So $V$ meets $T(X)$. By {prf:ref}`prop-dense`(1) the set $T(X)$ is dense in $X$. If $X$ is compact and $T$ is
continuous, then $T(X)$ is closed by {prf:ref}`thm-compact-to-hausdorff`(1), and so $T(X)=X$.
:::

:::{prf:theorem} Strong specification and mixing
:label: thm-strong-specification-and-mixing

Let $T\colon X\to X$ be a map of a nonempty metric space with strong specification. For all nonempty open sets $U,V\subseteq X$ there is
$N\in\mathbb{N}$ such that for every $n\geq N$ there is $y\in U$ with $T^n(y)\in V$. So $T$ is topologically mixing.
:::

:::{prf:proof}
Choose $u\in U$, $v\in V$, and $\varepsilon>0$ such that $U$ and $V$ contain the open balls with the radius $\varepsilon$ and the centres
$u$ and $v$, and let $\tau$ belong to $\varepsilon$ by strong specification. Let $N=\tau+1$ and $n\geq N$. By
{prf:ref}`prop-specification-with-prescribed-gaps` there is a point $y$ that $\varepsilon$-shadows the list $(u,1),(v,1)$ with the gap
$n-1$. So $y\in U$ and $T^n(y)\in V$.
:::

Topologically mixing maps are the subject of [](#sec-topological-mixing) ({prf:ref}`def-topological-mixing`). Weak specification does not
imply mixing. The following map visits its two points in turn, so that one can wait for the right moment, but one cannot prescribe it.

:::{prf:example} The exchange of two points
:label: ex-exchange-of-two-points

Let $X$ be a metric space with exactly two points, and let $T\colon X\to X$ exchange them. Then $T$ has weak specification, but not strong
specification.
:::

:::{prf:proof}
For all $z,v\in X$ we have $z=v$ or $T(z)=v$. Let $(x_1,n_1),\dots,(x_k,n_k)$ be a list of orbit segments. Let $y=x_1$ and $s_1=0$. If $s_i$
is already chosen for some $i<k$, then choose $g_i\in\{0,1\}$ with $T^{g_i}(T^{s_i+n_i}(y))=x_{i+1}$, and let $s_{i+1}=s_i+n_i+g_i$. Then
$T^{s_i}(y)=x_i$, and so $T^{s_i+j}(y)=T^j(x_i)$ for all $i$ and $j$. Hence $y$ $\varepsilon$-shadows the list with the gaps $g_i\leq1$, for
every $\varepsilon>0$, and $T$ has weak specification.

Let $a$ and $b$ be the two points. The sets $\{a\}$ and $\{b\}$ are open, and $T^n(a)=b$ holds only for odd $n$. So $T$ does not have strong
specification by {prf:ref}`thm-strong-specification-and-mixing`.
:::

Irrational rotations of the circle are further examples ({prf:ref}`ex-specification-property`(1)).

(sec-specification-permanence)=
## Factors, iterates, and products

A uniformly continuous map that commutes with the dynamics sends a point that follows given pieces of orbits to a point that follows their
images. So both properties are passed on to factors.

:::{prf:theorem} Specification of factors
:label: thm-specification-of-factors

Let $T\colon X\to X$ and $S\colon Y\to Y$ be maps of nonempty metric spaces, and let $\pi\colon X\to Y$ be a uniformly continuous and
surjective map with $\pi\circ T=S\circ\pi$. If $T$ has weak specification, then so does $S$. If $T$ has strong specification, then so does
$S$.
:::

:::{prf:proof}
Let $\varepsilon>0$. There is $\varepsilon'>0$ with $d(\pi(x),\pi(x'))<\varepsilon$ for all $x,x'\in X$ with $d(x,x')<\varepsilon'$. Let
$\tau$ belong to $\varepsilon'$ by the property of $T$. Let $(y_1,n_1),\dots,(y_k,n_k)$ be a list of orbit segments of $S$. Choose
$x_i\in X$ with $\pi(x_i)=y_i$. If $x$ is a point that $\varepsilon'$-shadows the list $(x_1,n_1),\dots,(x_k,n_k)$ with certain gaps, then
$\pi(x)$ $\varepsilon$-shadows the list $(y_1,n_1),\dots,(y_k,n_k)$ with the same gaps, because $\pi(T^n(x))=S^n(\pi(x))$ and
$\pi(T^n(x_i))=S^n(y_i)$ for all $n$.
:::

:::{prf:corollary} Specification on compact spaces
:label: cor-specification-on-compact-spaces

Let $X$ and $Y$ be nonempty compact metric spaces, let $T\colon X\to X$ and $S\colon Y\to Y$ be maps, and let $\varphi\colon X\to Y$ be a
homeomorphism with $\varphi\circ T=S\circ\varphi$. Then $T$ has weak specification if and only if $S$ has, and the same holds for strong
specification. In particular, for a map of a nonempty compact metrizable space both properties do not depend on the choice of the metric
that induces the topology.
:::

:::{prf:proof}
By {prf:ref}`thm-heine-cantor`(1) the maps $\varphi$ and $\varphi^{-1}$ are uniformly continuous. So {prf:ref}`thm-specification-of-factors`
applies to both of them. For the last statement let $\varphi$ be the identity map of a space with two metrics.
:::

Strong specification is also passed on to powers and to products. Conversely, under some hypotheses each of the two properties holds for a
map if it holds for one of its powers.

:::{prf:proposition} Iterates and products
:label: prop-specification-of-iterates-and-products

Let $T\colon X\to X$ be a map of a nonempty metric space, and let $k\geq1$.

1. If $T$ has strong specification, then so does $T^k$.
1. If $T$ is uniformly continuous and $T^k$ has weak specification, then $T$ has weak specification.
1. If $X$ is compact, $T$ is continuous, and $T^k$ has strong specification, then $T$ has strong specification.
1. If $T$ and a map $S\colon Y\to Y$ of a nonempty metric space have strong specification, then so does the map $T\times S$ of $X\times Y$
   with the metric $\max(d(x,x'),d(y,y'))$.
:::

:::{prf:proof}
(1) Let $\varepsilon>0$, and let $\tau$ belong to $\varepsilon$ by the strong specification of $T$. Let $(x_1,n_1),\dots,(x_l,n_l)$ be a
list of orbit segments of $T^k$. By {prf:ref}`prop-specification-with-prescribed-gaps` there is a point $y$ that $\varepsilon$-shadows the
list $(x_1,kn_1),\dots,(x_l,kn_l)$ of orbit segments of $T$ with all gaps equal to $k\tau\geq\tau$. All these segments begin at multiples of
$k$. So $y$ $\varepsilon$-shadows the given list for the map $T^k$ with all gaps equal to $\tau$.

For the proofs of (2) and (3) let $\varepsilon>0$. The maps $T^0,T^1,\dots,T^{k-1}$ are uniformly continuous, in (3) by
{prf:ref}`thm-heine-cantor`(1). So there is $\varepsilon'>0$ with $d(T^r(u),T^r(v))<\varepsilon$ for $0\leq r<k$ and for all $u,v\in X$ with
$d(u,v)<\varepsilon'$. Let $\tau'$ belong to $\varepsilon'$ by the property of $T^k$. Let $(x_1,n_1),\dots,(x_l,n_l)$ be a list of orbit
segments of $T$.

(2) Let $q_i$ be the least integer with $n_i\leq kq_i$. There is a point $y$ that $\varepsilon'$-shadows the list
$(x_1,q_1),\dots,(x_l,q_l)$ of orbit segments of $T^k$ with some gaps $g_i'\leq\tau'$. Let $s_i'$ be the times at which these segments
begin. For $0\leq n<n_i$ write $n=kj+r$ with $0\leq r<k$. Then $j<q_i$, so that $d(T^{k(s_i'+j)}(y),T^{kj}(x_i))<\varepsilon'$, and hence
$d(T^{ks_i'+n}(y),T^n(x_i))<\varepsilon$. So $y$ $\varepsilon$-shadows the given list for the map $T$, and the segments begin at the times
$ks_i'$. The gaps are $k(q_i+g_i')-n_i$. They lie between $0$ and $k-1+k\tau'$.

(3) The map $T^k$ is surjective by {prf:ref}`cor-weak-specification-and-surjectivity`, and so $T$ is surjective. Let $\tau=k\tau'+2k$, and
let $s_i$ be the times at which the given segments begin if all gaps are equal to $\tau$. Write $s_i=ka_i+r_i$ with $0\leq r_i<k$, choose
$z_i\in X$ with $T^{r_i}(z_i)=x_i$, and let $p_i$ be the least integer with $r_i+n_i\leq kp_i$. From $s_{i+1}=s_i+n_i+\tau$ we get

$$
k(a_{i+1}-a_i-p_i)=\tau-r_{i+1}-(kp_i-r_i-n_i)>\tau-2k=k\tau'.
$$

So the integers $a_{i+1}-a_i-p_i$ are at least $\tau'$. Moreover $a_1=0$. By {prf:ref}`prop-specification-with-prescribed-gaps` there is a
point $y$ that $\varepsilon'$-shadows the list $(z_1,p_1),\dots,(z_l,p_l)$ of orbit segments of $T^k$ such that these segments begin at the
times $a_i$. For $0\leq n<n_i$ write $r_i+n=kj+r$ with $0\leq r<k$. Then $j<p_i$, and so $d(T^{k(a_i+j)}(y),T^{kj}(z_i))<\varepsilon'$. We
apply $T^r$ and get $d(T^{s_i+n}(y),T^n(x_i))<\varepsilon$, because $k(a_i+j)+r=s_i+n$ and $T^{kj+r}(z_i)=T^n(T^{r_i}(z_i))=T^n(x_i)$. So
$y$ $\varepsilon$-shadows the given list with all gaps equal to $\tau$.

(4) Let $\varepsilon>0$, and let $\tau$ be the larger one of the two numbers that belong to $\varepsilon$ by the strong specification of $T$
and of $S$. For a list of orbit segments $((x_i,y_i),n_i)$ of $T\times S$ there are points $x$ and $y$ that $\varepsilon$-shadow the lists
of the segments $(x_i,n_i)$ and $(y_i,n_i)$ with all gaps equal to $\tau$, by {prf:ref}`prop-specification-with-prescribed-gaps`. So $(x,y)$
$\varepsilon$-shadows the given list with these gaps.
:::

Weak specification, by contrast, is not passed on to powers or to products. If $T$ exchanges the two points of a metric space with two
points, then $T$ has weak specification by {prf:ref}`ex-exchange-of-two-points`. But $T^2$ is the identity map, and the action of
$\mathbb{N}$ by the powers of $T\times T$ on the space with four points is not transitive. So $T^2$ and $T\times T$ do not have weak
specification, by {prf:ref}`thm-specification-and-transitivity`.

With strong specification an orbit can visit the neighbourhoods of two points in any prescribed order, at times that are fixed in advance.
So the number of orbit segments that can be told apart grows exponentially with their length.

:::{prf:theorem} Strong specification and entropy
:label: thm-specification-and-entropy

Let $T\colon X\to X$ be a map of a metric space $X$ with at least two points, and let $T$ have strong specification. Then the topological
entropy of $T$ is positive. More exactly, if $a,b\in X$ are different points and if $\tau$ belongs to $\varepsilon=\frac14d(a,b)$ by
{prf:ref}`def-specification-property`(b), then $h(T,X)\geq\frac{\log2}{\tau+1}$.
:::

:::{prf:proof}
Let $U$ be the entourage $\{(x,y):d(x,y)<\varepsilon\}$. Let $k\geq1$ and $n=(k-1)(\tau+1)+1$. For every word $w=w_1\cdots w_k$ with letters
$w_i\in\{a,b\}$ there is a point $y_w$ that $\varepsilon$-shadows the list $(w_1,1),\dots,(w_k,1)$ with all gaps equal to $\tau$. So
$d(T^{(i-1)(\tau+1)}(y_w),w_i)<\varepsilon$ for $1\leq i\leq k$. Let $w$ and $w'$ be words with $w_i\neq w_i'$ for some $i$, and let
$m=(i-1)(\tau+1)$. If there were a point $z$ with $(y_w,z)\in U^T_n$ and $(y_{w'},z)\in U^T_n$ in the notation of
{prf:ref}`def-dynamical-entourage`, then we would have $d(T^m(y_w),T^m(z))<\varepsilon$ and $d(T^m(y_{w'}),T^m(z))<\varepsilon$, because
$m<n$, and hence

$$
\begin{aligned}
d(a,b)=d(w_i,w_i')&\leq d(w_i,T^m(y_w))+d(T^m(y_w),T^m(z))\\
&\quad+d(T^m(z),T^m(y_{w'}))+d(T^m(y_{w'}),w_i')<4\varepsilon=d(a,b),
\end{aligned}
$$

a contradiction. So the sets $\{z:(y_w,z)\in U^T_n\}$ for the $2^k$ words $w$ are pairwise disjoint. They are not empty, and therefore the
points $y_w$ are different and form a $(U,n)$-dynamical net ({prf:ref}`def-dynamical-cover`). So $\mathrm{net}_n(T,X,U)\geq2^k$ for
$n=(k-1)(\tau+1)+1$, and

$$
h_{\mathrm{net}}(T,X,U)\geq\lim_{k\to\infty}\frac{k\log2}{(k-1)(\tau+1)+1}=\frac{\log2}{\tau+1}.
$$

By {prf:ref}`thm-entropy-nets` the topological entropy $h(T,X)$ is at least as large.
:::

Weak specification does not suffice. The isometries in {prf:ref}`ex-specification-property`(1) have weak specification, but their entropy is
$0$, because for an isometric map $T$ of a compact metric space and $U=\{(x,y):d(x,y)<\delta\}$ we have $U^T_n=U$ for all $n\geq1$, so that
the finite number $\mathrm{cov}_n(T,X,U)$ of {prf:ref}`def-dynamical-cover` does not depend on $n\geq1$.

(sec-specification-of-shifts)=
## Shifts and isometries

In a full shift an orbit segment is copied by writing down the corresponding word.

:::{prf:proposition} Full shifts of one-sided sequences
:label: prop-specification-of-one-sided-full-shifts

Let $A$ be a nonempty set, and let $A^{\mathbb{N}}$ carry the metric of first differences ({prf:ref}`def-first-difference-metric`). The
shift $\sigma$ of $A^{\mathbb{N}}$ has strong specification.
:::

:::{prf:proof}
Let $\varepsilon>0$, and choose $m\in\mathbb{N}$ with $2^{-m}<\varepsilon$. Let $(x^{(1)},n_1),\dots,(x^{(k)},n_k)$ be a list of orbit
segments, and let $s_1=0$ and $s_{i+1}=s_i+n_i+m$ for $i<k$. The sets $J_i=\{s_i,s_i+1,\dots,s_i+n_i+m-1\}$ of positions are pairwise
disjoint. So there is $y\in A^{\mathbb{N}}$ with $y_{s_i+c}=x^{(i)}_c$ for $0\leq c<n_i+m$ and $1\leq i\leq k$. For $0\leq j<n_i$ and
$0\leq c<m$ we have $j+c<n_i+m$, and hence $\sigma^{s_i+j}(y)_c=y_{s_i+j+c}=x^{(i)}_{j+c}=\sigma^j(x^{(i)})_c$. So $\sigma^{s_i+j}(y)$ and
$\sigma^j(x^{(i)})$ are equal at the positions $0,\dots,m-1$, and by {prf:ref}`prop-first-difference-metric`(2) their distance is at most
$2^{-m}<\varepsilon$. Hence $y$ $\varepsilon$-shadows the list with all gaps equal to $m$. So $\sigma$ has strong specification.
:::

The proof shows that the gap $\tau=m$ suffices for $\varepsilon$ if $2^{-m}<\varepsilon$.

In a topological Markov shift a word can follow another one only after a path in the digraph of the matrix from the last letter of the first
word to the first letter of the second one. If the matrix is irreducible, then there are such paths of bounded length. If the matrix is
primitive, then there are paths of every sufficiently large length.

:::{prf:theorem} Specification of topological Markov shifts
:label: thm-specification-of-markov-shifts

Let $A$ be a finite nonempty set, and let $T$ be a matrix with entries in $\{0,1\}$ and with rows and columns indexed by $A$. Suppose that
every letter has a successor and a predecessor. Let $X$ be $X_T$ or $X_T^+$, with a metric that induces its topology.

1. The shift $\sigma\colon X\to X$ has weak specification if and only if $T$ is irreducible.
1. The shift $\sigma\colon X\to X$ has strong specification if and only if $T$ is primitive.
:::

:::{prf:proof}
The space $X$ is compact by {prf:ref}`prop-markov-shifts-are-subshifts`(1) and {prf:ref}`prop-topology-of-subshifts`(1), and it is not empty
by {prf:ref}`cor-words-of-two-sided-markov-shifts` and {prf:ref}`prop-halves-of-two-sided-sequences`(1). By
{prf:ref}`thm-compact-uniformity` and {prf:ref}`prop-initial-uniformity`(2) the uniformity of every metric that induces the topology is the
one that is induced by the product uniformity.

First we prove for $X_T$ that the conditions on the matrix are sufficient. Let $\varepsilon>0$. By the description of the product uniformity
in {prf:ref}`def-initial-uniformity` there is $m\geq1$ such that $d(x,y)<\varepsilon$ for all $x,y\in X_T$ with $x_c=y_c$ for $|c|\leq m$.
Let $(x^{(1)},n_1),\dots,(x^{(k)},n_k)$ be a list of orbit segments, and let $w_i$ be the word

$$
w_i=x^{(i)}_{-m}x^{(i)}_{-m+1}\cdots x^{(i)}_{n_i-1+m}
$$

with $n_i+2m$ letters. Suppose that $r_1,\dots,r_{k-1}\geq1$ are numbers such that in the digraph of $T$ there is a path of length $r_i$
from the last letter of $w_i$ to the first letter of $w_{i+1}$. Then there is an admissible word that begins with $w_1$, continues with the
$r_1-1$ letters between the ends of the first path, with $w_2$, and so on, and ends with $w_k$. By
{prf:ref}`cor-words-of-two-sided-markov-shifts` it occurs at the position $-m$ in some $y\in X_T$. Let $s_i$ be the number such that $w_i$
occurs in $y$ at the position $s_i-m$. Then $s_1=0$ and $s_{i+1}=s_i+n_i+2m-1+r_i$. For $0\leq j<n_i$ and $|c|\leq m$ we have
$-m\leq j+c\leq n_i-1+m$, and so $\sigma^{s_i+j}(y)_c=y_{s_i+j+c}=x^{(i)}_{j+c}=\sigma^j(x^{(i)})_c$. Hence $y$ $\varepsilon$-shadows the
list with the gaps $g_i=2m-1+r_i$.

Let $T$ be irreducible. For all $a,b\in A$ there is a path of positive length from $a$ to $b$. Let $R$ be the largest length of such a path
if we choose one path for each of the finitely many pairs $(a,b)$. Then we can choose $r_i\leq R$, and the gaps are at most $2m-1+R$. So
$\sigma$ has weak specification. Let $T$ be primitive. There is $q\geq1$ such that all entries of $T^q$ are positive, and by
{prf:ref}`thm-matrix-powers-paths` there are paths of length $q$ between any two letters. So we can choose $r_i=q$ for every $i$, and all
gaps are equal to $2m-1+q$. So $\sigma$ has strong specification.

The map $\rho_0\colon X_T\to X_T^+$ that sends $x$ to $(x_n)_{n\in\mathbb{N}}$ is continuous and commutes with $\sigma$
({prf:ref}`prop-reading-from-a-coordinate`), and it is surjective, because every letter has a predecessor
({prf:ref}`prop-halves-of-two-sided-sequences`(3)). It is uniformly continuous by {prf:ref}`thm-heine-cantor`(1). So by
{prf:ref}`thm-specification-of-factors` the shift of $X_T^+$ has weak or strong specification if the shift of $X_T$ has it. This proves the
sufficiency of the conditions for $X_T^+$. It also shows that for the converse it is enough to consider $X_T^+$.

If the shift of $X_T^+$ has weak specification, then for all nonempty open sets $V,V'\subseteq X_T^+$ there is $n\in\mathbb{N}$ with
$\sigma^n(V)\cap V'\neq\varnothing$ ({prf:ref}`thm-specification-and-transitivity`). By {prf:ref}`thm-transitive-markov-shifts` the matrix
$T$ is irreducible. If the shift of $X_T^+$ has strong specification, then it is topologically mixing by
{prf:ref}`thm-strong-specification-and-mixing`, and so $T$ is primitive by {prf:ref}`prop-mixing-markov-shifts`.
:::

So for these shifts weak specification is the same as topological transitivity of the map $\sigma$
({prf:ref}`def-topologically-transitive-map` and {prf:ref}`thm-transitive-markov-shifts`), and strong specification is the same as
topological mixing ({prf:ref}`prop-mixing-markov-shifts`). For example, the golden mean shift of {prf:ref}`ex-markov-shifts`(1) has strong
specification, because all entries of the square of its matrix are positive.

If distances are preserved, then an orbit that comes close to the first point of a segment follows the whole segment. So for an isometric
map only the times matter at which an orbit comes near to a given point.

:::{prf:proposition} Isometric maps
:label: prop-specification-of-isometries

Let $T\colon X\to X$ be an isometric map of a nonempty metric space.

1. The map $T$ has weak specification if and only if $X$ is totally bounded and the forward orbit $\{T^n(x):n\in\mathbb{N}\}$ of every point
   $x\in X$ is dense in $X$. If $X$ is compact, then $T$ has weak specification if and only if all forward orbits are dense.
1. The map $T$ has strong specification if and only if $X$ has only one point.
:::

:::{prf:proof}
(1) All powers $T^n$ are isometric ({prf:ref}`prop-isometric-maps`(2)). Let $T$ have weak specification, let $\varepsilon>0$, let $\tau$
belong to $\varepsilon$, and let $x,v\in X$. The list $(x,1),(v,1)$ is $\varepsilon$-shadowed by a point $y$ with some gap $g\leq\tau$. So
$d(y,x)<\varepsilon$ and $d(T^{1+g}(y),v)<\varepsilon$, which gives
$d(T^{1+g}(x),v)\leq d(T^{1+g}(x),T^{1+g}(y))+d(T^{1+g}(y),v)<2\varepsilon$. Hence the open balls with the radius $2\varepsilon$ and the
centres $T(x),T^2(x),\dots,T^{\tau+1}(x)$ cover $X$. As $\varepsilon$ is arbitrary, $X$ is totally bounded, and the forward orbit of $x$ is
dense.

Conversely, let $X$ be totally bounded, let all forward orbits be dense, and let $\varepsilon>0$. There are points $v_1,\dots,v_r\in X$ such
that the open balls with these centres and the radius $\frac\varepsilon3$ cover $X$. For $1\leq p,q\leq r$ choose $g_{pq}\in\mathbb{N}$ with
$d(T^{g_{pq}}(v_p),v_q)<\frac\varepsilon3$, and let $\tau$ be the largest of these numbers. Let $z,v\in X$. There are $p$ and $q$ with
$d(z,v_p)<\frac\varepsilon3$ and $d(v,v_q)<\frac\varepsilon3$. For $g=g_{pq}\leq\tau$ we get

$$
d(T^g(z),v)\leq d(T^g(z),T^g(v_p))+d(T^g(v_p),v_q)+d(v_q,v)<\varepsilon,
$$

because $T^g$ is isometric. Let $(x_1,n_1),\dots,(x_k,n_k)$ be a list of orbit segments. Let $y=x_1$ and $s_1=0$. If $s_i$ is already
chosen, then choose $g_i\leq\tau$ with $d(T^{g_i}(T^{s_i+n_i}(y)),x_{i+1})<\varepsilon$, and let $s_{i+1}=s_i+n_i+g_i$. Since $T$ is
isometric, $d(T^{s_i+j}(y),T^j(x_i))=d(T^{s_i}(y),x_i)<\varepsilon$ for all $i$ and $j$. So $y$ $\varepsilon$-shadows the list with the gaps
$g_i$. The last statement of (1) holds because compact sets are totally bounded ({prf:ref}`prop-totally-bounded-sets`(3)).

(2) A map of a space with one point has strong specification. Conversely, let $T$ have strong specification, let $\varepsilon>0$, let $\tau$
belong to $\varepsilon$, and let $a,b,b'\in X$. The list $(a,1),(b,1)$ is $\varepsilon$-shadowed by a point $y$ with the gap $\tau$. So
$d(y,a)<\varepsilon$ and $d(T^{\tau+1}(y),b)<\varepsilon$, which gives $d(T^{\tau+1}(a),b)<2\varepsilon$. In the same way
$d(T^{\tau+1}(a),b')<2\varepsilon$, and so $d(b,b')<4\varepsilon$. As $\varepsilon$ is arbitrary, $b=b'$.
:::

:::{prf:example} Maps with and without specification
:label: ex-specification-property

1. A permutation of a finite metric space with at least two points that consists of a single cycle has weak specification, but it does not
   have strong specification. The same holds for the rotation $x\mapsto x+\alpha+\mathbb{Z}$ of the circle $\mathbb{R}/\mathbb{Z}$ if
   $\alpha$ is irrational.
1. The identity map of a metric space with at least two points does not have weak specification.
1. The map $T(x)=2x$ of the circle $\mathbb{R}/\mathbb{Z}$ has strong specification.
:::

:::{prf:proof}
(1) On a finite set all metrics induce the discrete topology. So by {prf:ref}`cor-specification-on-compact-spaces` we can assume that any
two different points have the distance $1$, and then every permutation is isometric. All forward orbits of a permutation that consists of a
single cycle are the whole space. A rotation of the circle is isometric. Let $\alpha$ be irrational, let $N\geq1$, and let $\|z\|=d(z,0)$
for $z\in\mathbb{R}/\mathbb{Z}$. Two of the $N+1$ points $n\alpha+\mathbb{Z}$ with $0\leq n\leq N$ have a distance of at most $\frac1N$, and
so there is $n\geq1$ with $0<\|n\alpha+\mathbb{Z}\|\leq\frac1N$. The multiples of $n\alpha$ divide the circle into arcs of length at most
$\frac1N$. So every forward orbit comes within the distance $\frac1N$ of every point, and all forward orbits are dense. In both cases the
claims follow from {prf:ref}`prop-specification-of-isometries`.

(2) The identity map is isometric, and its forward orbits have only one point. So this follows from
{prf:ref}`prop-specification-of-isometries`(1).

(3) Let $\pi\colon\{0,1\}^{\mathbb{N}}\to\mathbb{R}/\mathbb{Z}$ be the map with $\pi(x)=\sum_{n\geq0}x_n2^{-n-1}+\mathbb{Z}$. It is
continuous and surjective by {prf:ref}`lem-binary-expansions`, and $\pi(\sigma(x))=\sum_{n\geq0}x_{n+1}2^{-n-1}+\mathbb{Z}=2\pi(x)$, because
$x_0$ is an integer. The metric of first differences induces the product topology of the compact space $\{0,1\}^{\mathbb{N}}$ by
{prf:ref}`prop-first-difference-metric`(3), and so $\pi$ is uniformly continuous by {prf:ref}`thm-heine-cantor`(1). The claim follows from
{prf:ref}`prop-specification-of-one-sided-full-shifts` and {prf:ref}`thm-specification-of-factors`.
:::

(sec-specification-of-flows)=
## Specification of flows

For a flow of the real line the lengths of the orbit segments and the gaps are nonnegative real numbers. The segments include both of their
endpoints, so that a segment of length $0$ is a point.

:::{prf:definition} Weak and strong specification of a flow
:label: def-specification-of-flows

Let $\varphi$ be a flow of $\mathbb{R}$ on a nonempty metric space $X$. An *orbit segment* of $\varphi$ is a pair $(x,\ell)$ with $x\in X$
and $\ell\geq0$. The number $\ell$ is its *length*. Let $(x_1,\ell_1),\dots,(x_k,\ell_k)$ with $k\geq1$ be a list of orbit segments, let
$g_1,\dots,g_{k-1}\geq0$ be real numbers, and let $\varepsilon>0$. Put $s_1=0$ and $s_{i+1}=s_i+\ell_i+g_i$ for $1\leq i<k$. A point
$y\in X$ *$\varepsilon$-shadows* the list with the *gaps* $g_1,\dots,g_{k-1}$ if

$$
d(\varphi_{s_i+t}(y),\varphi_t(x_i))<\varepsilon\qquad\text{for }1\leq i\leq k\text{ and }0\leq t\leq\ell_i.
$$

- (a) Let $\varepsilon>0$, $\tau\geq0$, and $L\geq0$. We say that $\varphi$ has *weak specification at the scale* $\varepsilon$ *with the
  gap bound* $\tau$ *for segments of length at least* $L$ if for every list of orbit segments with $\ell_i\geq L$ for all $i$ there are gaps
  $g_i\leq\tau$ and a point that $\varepsilon$-shadows the list with these gaps.
- (b) The flow $\varphi$ has *weak specification* if for every $\varepsilon>0$ there is $\tau\geq0$ such that $\varphi$ has weak
  specification at the scale $\varepsilon$ with the gap bound $\tau$ for segments of length at least $0$.
- (c) The flow $\varphi$ has *strong specification* if for every $\varepsilon>0$ there is $\tau\geq0$ such that for every list of orbit
  segments there is a point that $\varepsilon$-shadows the list with the gaps $g_1=\dots=g_{k-1}=\tau$.
:::

:::{prf:theorem} Consequences of specification for flows
:label: thm-consequences-of-specification-for-flows

Let $\varphi$ be a flow of $\mathbb{R}$ on a nonempty metric space $X$.

1. If $\varphi$ has strong specification, then it has weak specification.
1. Let $\varphi$ have weak specification. For all nonempty open sets $U,V\subseteq X$ there are $t>0$ and $y\in U$ with $\varphi_t(y)\in V$.
   In particular the action $(t,x)\mapsto\varphi_t(x)$ of the monoid $[0,\infty)$ on $X$ is topologically transitive.
1. Let $\psi$ be a flow of $\mathbb{R}$ on a metric space $Y$, and let $\pi\colon X\to Y$ be a semiconjugacy from $\varphi$ to $\psi$ that
   is uniformly continuous. If $\varphi$ has weak specification, then so does $\psi$. If $\varphi$ has strong specification, then so does
   $\psi$.
:::

:::{prf:proof}
(1) The number $\tau$ in the definition of strong specification is a gap bound.

(2) Choose $u\in U$, $v\in V$, and $\varepsilon>0$ such that $U$ and $V$ contain the open balls with the radius $\varepsilon$ and the
centres $u$ and $v$. The list $(u,1),(v,1)$ is $\varepsilon$-shadowed by a point $y$ with some gap $g\geq0$. So $d(y,u)<\varepsilon$ and
$d(\varphi_{1+g}(y),v)<\varepsilon$. Hence $y\in U$ and $\varphi_{1+g}(y)\in V$.

(3) Let $\varepsilon>0$. There is $\varepsilon'>0$ with $d(\pi(x),\pi(x'))<\varepsilon$ for all $x,x'\in X$ with $d(x,x')<\varepsilon'$. Let
$\tau$ belong to $\varepsilon'$ by the property of $\varphi$. For a list of orbit segments $(y_i,\ell_i)$ of $\psi$ choose $x_i\in X$ with
$\pi(x_i)=y_i$. If $x$ is a point that $\varepsilon'$-shadows the list of the segments $(x_i,\ell_i)$ with certain gaps, then $\pi(x)$
$\varepsilon$-shadows the list of the segments $(y_i,\ell_i)$ with the same gaps, because $\pi$ is equivariant.
:::

In a flow with strong specification the gaps can be prescribed as in {prf:ref}`prop-specification-with-prescribed-gaps`, with the same
proof. So for all nonempty open sets $U,V\subseteq X$ there is $t_0\geq0$ such that for every $t\geq t_0$ there is $y\in U$ with
$\varphi_t(y)\in V$. This says that the flow is topologically mixing ({prf:ref}`def-topological-mixing`).

To verify weak specification it is enough to consider long orbit segments. A short segment is the beginning of a longer one, and the
superfluous time is added to the gap that follows.

:::{prf:proposition} Shorter orbit segments
:label: prop-specification-from-long-segments

Let $\varphi$ be a flow of $\mathbb{R}$ on a nonempty metric space, let $\varepsilon>0$ and $\tau\geq0$, and let $0\leq L'\leq L$. If
$\varphi$ has weak specification at the scale $\varepsilon$ with the gap bound $\tau$ for segments of length at least $L$, then it has weak
specification at the scale $\varepsilon$ with the gap bound $\tau+L-L'$ for segments of length at least $L'$.
:::

:::{prf:proof}
Let $(x_1,\ell_1),\dots,(x_k,\ell_k)$ be a list of orbit segments with $\ell_i\geq L'$. Let $\ell_i'=\max(\ell_i,L)$. There are gaps
$g_i'\leq\tau$ and a point $y$ that $\varepsilon$-shadows the list $(x_1,\ell_1'),\dots,(x_k,\ell_k')$ with these gaps. The given segments
are contained in these segments. So $y$ $\varepsilon$-shadows the given list with the gaps $g_i=\ell_i'-\ell_i+g_i'$, because then the
segments begin at the same times. If $\ell_i\geq L$, then $\ell_i'-\ell_i=0$, and otherwise $\ell_i'-\ell_i=L-\ell_i\leq L-L'$. So
$g_i\leq\tau+L-L'$.
:::

:::{prf:corollary} Weak specification from long orbit segments
:label: cor-weak-specification-from-long-segments

Let $\varphi$ be a flow of $\mathbb{R}$ on a nonempty metric space, and let $L\geq0$. Then $\varphi$ has weak specification if and only if
for every $\varepsilon>0$ there is $\tau\geq0$ such that $\varphi$ has weak specification at the scale $\varepsilon$ with the gap bound
$\tau$ for segments of length at least $L$.
:::

:::{prf:proof}
If $\varphi$ has weak specification, then the condition holds with the same $\tau$ for the segments of length at least $L$. The converse is
{prf:ref}`prop-specification-from-long-segments` with $L'=0$.
:::

The same statement and the same proof hold for maps, with integers in place of real numbers.

:::{prf:example} The rotation flow of the circle
:label: ex-specification-of-flows

The flow $\varphi_t(x)=x+t+\mathbb{Z}$ of $\mathbb{R}$ on the circle $\mathbb{R}/\mathbb{Z}$ has weak specification, but it does not have
strong specification.
:::

:::{prf:proof}
All maps $\varphi_t$ are isometric. For a list $(x_1,\ell_1),\dots,(x_k,\ell_k)$ of orbit segments let $y=x_1$ and $s_1=0$, and choose one
after the other $g_i\in[0,1)$ with $\varphi_{s_i+\ell_i+g_i}(y)=x_{i+1}$, where $s_{i+1}=s_i+\ell_i+g_i$. Then
$\varphi_{s_i+t}(y)=\varphi_t(x_i)$ for all $i$ and $t$. So $\tau=1$ is a gap bound for every $\varepsilon$.

Suppose that $\varphi$ has strong specification, and let $\tau$ belong to $\varepsilon=\frac18$. For all $a,b\in\mathbb{R}/\mathbb{Z}$ the
list $(a,0),(b,0)$ is $\varepsilon$-shadowed by a point $y$ with the gap $\tau$, and so
$d(\varphi_\tau(a),b)\leq d(\varphi_\tau(a),\varphi_\tau(y))+d(\varphi_\tau(y),b)<\frac14$. This is false for $b=\varphi_\tau(a)+\frac12$.
:::

% history

Bowen introduced specifications in 1971, in a paper on the periodic points and the invariant measures of Axiom A diffeomorphisms (Section
2.9 of {cite}`Bowen1971Axiom`). The survey of Kwietniak, Łącka, and Oprocha describes the result. Each basic set of such a diffeomorphism
$T$ is the union of finitely many disjoint closed sets that $T$ permutes cyclically, and if $m$ is their number, then the restriction of
$T^m$ to each of them has the periodic form of the property: every finite list of pieces of orbits, separated by gaps that are long enough
for the given error, is followed by a periodic point (Section 2 of {cite}`KwietniakLackaOprocha2016`). Bowen's paper also proves that, on a
space with more than one point, the systems that are called C-dense there have positive topological entropy (Proposition 4.3 of
{cite}`Bowen1971Axiom`). The survey remarks that the proof applies to all systems with the periodic form of the property (Section 2,
footnote 2 of {cite}`KwietniakLackaOprocha2016`).

The survey considers continuous maps of compact metric spaces and, for a list of pieces of orbits with sufficiently long gaps, points $y$
such that $T^n(y)$ is close to $T^n(x_i)$ at the times $n$ that belong to the piece number $i$. It explains that for surjective maps this is
the property in {prf:ref}`prop-specification-with-prescribed-gaps`, and that other maps can have the first property without the second
(Definition 3 and Example 4 of {cite}`KwietniakLackaOprocha2016`). It states that the first property is passed on to iterates, products of
two systems, and factors, and that it implies mixing if the map is surjective (Theorem 5 of {cite}`KwietniakLackaOprocha2016`), with a
reference to the book of Denker, Grillenberger, and Sigmund {cite:p}`DenkerGrillenbergerSigmund1976`, which we have not seen. It also
reports Blokh's theorem that a continuous map of the interval $[0,1]$ into itself has the periodic form of the property if and only if it is
topologically mixing (Theorem 12 of {cite}`KwietniakLackaOprocha2016`). Weak specification is in the survey the property in which the
necessary gaps may grow with the lengths of the pieces, but more slowly than these lengths (Definition 14 of
{cite}`KwietniakLackaOprocha2016`).

For symbolic systems, Weiss remarked in 1973 that irreducible sofic systems, which are images of subshifts of finite type, have the
specification property. This is deduced from a result of Sigmund {cite:p}`Sigmund1974`, in a paper that we have not seen, and said to follow
also from a direct argument (§ 6, Remark 2, p. 472 of {cite}`Weiss1973`). The remark does not say which form of the property is meant. It is
true for weak specification, because in these systems any two admissible words can be joined by a word whose length is at most a fixed
number. It is not true for strong specification, because an irreducible system need not be mixing. The shift exchanges the two sequences in
which the letters $1$ and $2$ alternate. These sequences form an irreducible system, which has only weak specification
({prf:ref}`ex-exchange-of-two-points`). The survey of Kwietniak, Łącka, and Oprocha reports the remark for mixing sofic shifts and the
periodic form of the property (Section 2 of {cite}`KwietniakLackaOprocha2016`).

In a survey of 2021 Climenhaga and Thompson note that transitive subshifts of finite type have the property with bounded gaps, that mixing
ones have the property with equal gaps, and that the latter property implies mixing (Section 3.1 of {cite}`ClimenhagaThompson2021`).
{prf:ref}`thm-specification-of-markov-shifts` is the corresponding statement for matrices.

Constantine, Lafont, and Thompson report that Bowen introduced the specification property for flows in the early 1970s. They say that in the
original form the point that follows the pieces has to be periodic and the gaps have to be close to a fixed number. For the exact definition
they refer to Bowen's paper of 1972 on the periodic orbits of hyperbolic flows {cite:p}`Bowen1972`, which we have not seen, and to a
textbook (Sections 1 and 2.1 of {cite}`ConstantineLafontThompson2020`). The form for flows with gaps that are only bounded is used by
Climenhaga and Thompson in their work on equilibrium states, for families of orbit segments on compact metric spaces, and so is the
corresponding form for homeomorphisms (Sections 2.3 and 5.3 of {cite}`ClimenhagaThompson2016`). They call it weak specification, and they
distinguish it from the form in which all gaps are equal. They compare it with a definition for flows in a paper of Franco of 1977
{cite:p}`Franco1977`, which we have not seen: there the gaps are close to a fixed number, and the point can be chosen periodic (Section 2.3
of {cite}`ClimenhagaThompson2016`). They also consider families for which only the segments above a certain length can be followed
(Definitions 2.5 and 5.2 of {cite}`ClimenhagaThompson2016`).

Specification has also been studied for actions of groups. In an announcement of 1972 Ruelle extended the notion, in the periodic form, to
actions of $\mathbb{Z}^\nu$ by homeomorphisms on compact metrizable spaces (2.2, pp. 988–989 of {cite}`Ruelle1972`). The full paper appeared
in 1973 {cite:p}`Ruelle1973`. We have not seen it in print. A typescript of February 1972 with the same title defines weak specification
without periodic points and strong specification with periodic points (1.2 and 1.3, pp. 3–4 of {cite}`Ruelle1972Typescript`). For continuous
actions of a countable group on a compact metrizable space Chung and Li define weak specification, in which finite subsets of the group take
the place of the intervals, and strong specification, which also provides periodic points (Section 6, Definition 6.1 of
{cite}`ChungLi2015`). Ceccherini-Silberstein and Coornaert treat the weak form for uniformly continuous actions on uniform spaces, and they
show that it is passed on to factors by uniformly continuous maps, and to arbitrary products (Section 6 of
{cite}`CeccheriniSilbersteinCoornaert2021`). In these papers the gaps can be prescribed. So their weak specification corresponds, for the
group $\mathbb{Z}$, to the strong specification of this page.

% formalisation-note

The formalisation links on this page point to Tau Ceti, in the directory `TauCeti/Dynamics/Specification` (by the Tau Ceti contributors).
Mathlib does not define the specification property. The definitions for maps and for flows, their first consequences, and the statements on
factors are in `Basic.lean`. They are given there for pseudometric spaces, and a segment is described by the time at which it begins. The
passage from long to short orbit segments of a flow is in `ShortSegment.lean`. The strong specification of the one-sided full shift and the
exchange of two points ({prf:ref}`ex-exchange-of-two-points`) are in the files `FullShift.lean` and `Swap.lean` of the directory
`TauCeti/Examples/Dynamics/Specification`. Prescribed gaps, the surjectivity in {prf:ref}`cor-weak-specification-and-surjectivity`, mixing,
compact spaces with two metrics or with a homeomorphism ({prf:ref}`cor-specification-on-compact-spaces`), iterates and products, the
positive entropy, topological Markov shifts, isometric maps in general, and the other examples are not in these files.
