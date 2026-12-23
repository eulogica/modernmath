(sec-extended-real-numbers)=
# The extended real numbers

Measures, suprema of families of functions, and limits superior of sequences have their values in the set $[-\infty,\infty]$ of the extended real numbers or in its subset $[0,\infty]$. This page describes the topology of these sets and says at which points the algebraic operations are continuous.

The space $[-\infty,\infty]$ is homeomorphic to a compact interval, and $\mathbb{R}$ is a dense open subspace ({prf:ref}`thm-extended-real-topology`). The natural numbers together with $\infty$ form a closed subspace, the one-point compactification of the discrete space $\mathbb{N}$ ({prf:ref}`prop-extended-natural-numbers`). Addition is continuous wherever the sum is defined ({prf:ref}`thm-extended-addition`), and multiplication is continuous except at the points where one factor is $0$ and the other is infinite ({prf:ref}`thm-extended-multiplication`). From this one obtains the rules for limits superior of sums and products ({prf:ref}`thm-limsup-sums-products`). The last part treats extended pseudometrics as continuous functions with values in $[0,\infty]$ ({prf:ref}`prop-extended-distance`).

Limits superior and their relation to cluster points are treated on [](#sec-monotone-maps), semicontinuous functions on [](#sec-semicontinuous-functions), and the topology of the real line on [](#sec-topology-of-the-line). The numbers in $\mathbb{R}$ are called finite.

:::{prf:definition} Extended real numbers
:label: def-extended-real-numbers

The set of *extended real numbers* is $[-\infty,\infty]=\mathbb{R}\cup\{-\infty,\infty\}$ with the linear order that extends the order of $\mathbb{R}$ and satisfies $-\infty<x<\infty$ for all $x\in\mathbb{R}$. It carries the order topology. The subset $[0,\infty]$ and the set $\overline{\mathbb{N}}=\mathbb{N}\cup\{\infty\}\subseteq[0,\infty]$ of the *extended natural numbers* carry the order topologies of the restricted orders.

The operations of $\mathbb{R}$ are extended as follows. We put $-(\infty)=-\infty$ and $-(-\infty)=\infty$. The sum $x+y$ is $\infty$ if one of the numbers $x$ and $y$ is $\infty$ and the other is not $-\infty$, and it is $-\infty$ if one of them is $-\infty$ and the other is not $\infty$. The sums $\infty+(-\infty)$ and $(-\infty)+\infty$ are not defined. For $x>0$ we put $x\cdot\infty=\infty\cdot x=\infty$ and $x\cdot(-\infty)=(-\infty)\cdot x=-\infty$, and for $x<0$ the signs are exchanged. Moreover $0\cdot x=x\cdot0=0$ for all $x\in[-\infty,\infty]$. On $[0,\infty]$ we put $\frac10=\infty$ and $\frac1\infty=0$.
:::

So $[0,\infty]$ is a commutative semiring: sums and products are defined for all elements, they are associative and commutative, and the distributive law holds.

:::{prf:theorem} Topology of the extended real line
:label: thm-extended-real-topology

Let $h\colon[-\infty,\infty]\to[-1,1]$ be the map with $h(x)=\frac{x}{1+|x|}$ for $x\in\mathbb{R}$, $h(\infty)=1$, and $h(-\infty)=-1$.

1. The map $h$ is a strictly increasing homeomorphism. It maps $[0,\infty]$ onto $[0,1]$ and $\mathbb{R}$ onto $(-1,1)$. So $[-\infty,\infty]$ and $[0,\infty]$ are compact, connected, metrizable, and second countable spaces.
1. The inclusion $\mathbb{R}\to[-\infty,\infty]$ is an open embedding with dense image, and so is the inclusion $[0,\infty)\to[0,\infty]$. The inclusion $[0,\infty]\to[-\infty,\infty]$ is a closed embedding.
1. The sets $(a,\infty]$ with $a\in\mathbb{R}$ form a fundamental system of neighbourhoods of $\infty$ in $[-\infty,\infty]$. It suffices to take $a\in\mathbb{N}$. The sets $[-\infty,a)$ with $a\in\mathbb{R}$ form a fundamental system of neighbourhoods of $-\infty$. So a map $f\colon I\to[-\infty,\infty]$ has the limit $\infty$ along a filter $\mathcal{F}$ on $I$ if and only if $\{i\in I:f(i)>a\}\in\mathcal{F}$ for every $a\in\mathbb{R}$.
1. The intervals $(a,b)$, $(a,\infty]$, and $[-\infty,b)$ with rational numbers $a<b$ form a countable base of the topology of $[-\infty,\infty]$.

:::

:::{prf:proof}
(1) For $x\ge0$ we have $h(x)=1-\frac1{1+x}$, so $h$ is strictly increasing on $[0,\infty)$ and maps this interval onto $[0,1)$. Since $h(-x)=-h(x)$, the map $h$ is an isomorphism of the ordered set $[-\infty,\infty]$ onto $[-1,1]$. So it is a homeomorphism for the order topologies. The order topology of the interval $[-1,1]$ is the usual topology by {prf:ref}`prop-order-topology-subspace`(2). The remaining claims are known properties of the intervals $[-1,1]$ and $[0,1]$.

(2) The sets $\mathbb{R}$ and $[0,\infty]$ are convex in $[-\infty,\infty]$, and $[0,\infty)$ is convex in $[0,\infty]$. So by {prf:ref}`prop-order-topology-subspace`(2) their subspace topologies are their order topologies, and for $\mathbb{R}$ and $[0,\infty)$ these are the usual topologies. The sets $\mathbb{R}=(-\infty,\infty)$ and $[0,\infty)$ are open in $[-\infty,\infty]$ and $[0,\infty]$ respectively, and $[0,\infty]$ is the complement of an open ray. By (1) the sets $\mathbb{R}$ and $[0,\infty)$ are dense, because $(-1,1)$ is dense in $[-1,1]$ and $[0,1)$ in $[0,1]$.

(3) By {prf:ref}`prop-order-topology-base`(2) every neighbourhood of $\infty$ contains a set $(a,\infty]$ with $a<\infty$. There is a natural number $n\ge a$, and $(n,\infty]\subseteq(a,\infty]$. The other claims follow in the same way.

(4) These sets are open. Let $U$ be an open set and $x\in U$. If $x\in\mathbb{R}$, there are rational numbers $a<x<b$ with $(a,b)\subseteq U$ by (2) and {prf:ref}`prop-rationals-irrationals-dense`(3). For $x=\pm\infty$ the claim follows from (3).
:::

:::{prf:proposition} Extended natural numbers
:label: prop-extended-natural-numbers

1. The inclusion of $\overline{\mathbb{N}}$ in $[0,\infty]$ is a closed embedding. So $\overline{\mathbb{N}}$ is a compact metrizable space.
1. Every point $n\in\mathbb{N}$ is isolated in $\overline{\mathbb{N}}$, and the sets $\{m\in\mathbb{N}:m\ge n\}\cup\{\infty\}$ with $n\in\mathbb{N}$ form a fundamental system of neighbourhoods of $\infty$.
1. The topology of $\overline{\mathbb{N}}$ is the topology of the one-point compactification of the discrete space $\mathbb{N}$. So a map $f$ from $\overline{\mathbb{N}}$ to a topological space is continuous if and only if the sequence $(f(n))_{n\in\mathbb{N}}$ converges to $f(\infty)$.

:::

:::{prf:proof}
(1) For $x\in[0,\infty)$ the set $\{n\in\overline{\mathbb{N}}:n>x\}$ is the open ray of the elements greater than $\lfloor x\rfloor$ in $\overline{\mathbb{N}}$, and $\{n\in\overline{\mathbb{N}}:n<x\}$ is the open ray of the elements less than $\lceil x\rceil$. For $x=\infty$ these sets are $\emptyset$ and an open ray. So the subspace topology of $\overline{\mathbb{N}}$ is the order topology by {prf:ref}`prop-order-topology-subspace`(1). The complement of $\overline{\mathbb{N}}$ in $[0,\infty]$ is the union of the open intervals $(n,n+1)$ with $n\in\mathbb{N}$. The second claim follows from {prf:ref}`thm-extended-real-topology`(1).

(2) The set $\{n\}$ is open, since it is the intersection of $\overline{\mathbb{N}}$ with the open subset $\{x\in[0,\infty]:n-1<x<n+1\}$ of $[0,\infty]$. The second claim follows from {prf:ref}`thm-extended-real-topology`(3).

(3) By (1) and (2) the space $\overline{\mathbb{N}}$ is a compact Hausdorff space, and $\mathbb{N}$ is a discrete subspace whose complement is one point. So {prf:ref}`thm-one-point-uniqueness` applies, and the second claim is {prf:ref}`prop-one-point-maps`(3).
:::

:::{prf:theorem} Continuity of addition
:label: thm-extended-addition

Let $D$ be the set of all $(x,y)\in[-\infty,\infty]\times[-\infty,\infty]$ that are different from $(\infty,-\infty)$ and $(-\infty,\infty)$.

1. The set $D$ is open, and the map $D\to[-\infty,\infty]$, $(x,y)\mapsto x+y$ is continuous. In particular $x\mapsto x+a$ is a homeomorphism of $[-\infty,\infty]$ onto itself for $a\in\mathbb{R}$, and addition is continuous on $[0,\infty]\times[0,\infty]$ and on $\overline{\mathbb{N}}\times\overline{\mathbb{N}}$.
1. For every $c\in[-\infty,\infty]$ there are sequences $(x_n)$ and $(y_n)$ in $\mathbb{R}$ with $x_n\to\infty$, $y_n\to-\infty$, and $x_n+y_n\to c$. So $x+y$ has no limit at the points $(\infty,-\infty)$ and $(-\infty,\infty)$.
1. The map $x\mapsto-x$ is a homeomorphism of $[-\infty,\infty]$ onto itself.

:::

:::{prf:proof}
(3) This map is an anti-automorphism of the ordered set $[-\infty,\infty]$, so it maps open rays to open rays, and it is its own inverse.

(1) The complement of $D$ is finite, so $D$ is open. The set $\mathbb{R}\times\mathbb{R}$ is open in $D$, and addition is continuous on it. Let now $(x,y)\in D$ with $x=\infty$, so $y>-\infty$. Choose a real number $b<y$. Let $a\in\mathbb{R}$. For $x'>a-b$ and $y'>b$ we have $x'+y'>a$. By {prf:ref}`thm-extended-real-topology`(3) addition is continuous at $(x,y)$. The case $y=\infty$ is symmetric. If $x=-\infty$ or $y=-\infty$, the claim follows from the cases already treated by (3), because $x+y=-((-x)+(-y))$. For $a\in\mathbb{R}$ the inverse of the map $x\mapsto x+a$ is $x\mapsto x-a$. The last claims follow, since $[0,\infty]$ and $\overline{\mathbb{N}}$ are subspaces that are closed under addition.

(2) For $c\in\mathbb{R}$ take $x_n=n+c$ and $y_n=-n$, for $c=\infty$ take $x_n=2n$ and $y_n=-n$, and for $c=-\infty$ take $x_n=n$ and $y_n=-2n$. At $(-\infty,\infty)$ exchange the two sequences.
:::

:::{prf:theorem} Continuity of multiplication
:label: thm-extended-multiplication

1. The multiplication, as a map from $[-\infty,\infty]\times[-\infty,\infty]$ to $[-\infty,\infty]$, is continuous at every point except the four points $(0,\infty)$, $(0,-\infty)$, $(\infty,0)$, and $(-\infty,0)$.
1. For every $c\in[-\infty,\infty]$ there are sequences $(x_n)$ and $(y_n)$ in $\mathbb{R}$ with $x_n\to0$, $y_n\to\infty$, and $x_ny_n\to c$. So $xy$ has no limit at the four points of (1).
1. For $a\in\mathbb{R}$ the map $x\mapsto ax$ from $[-\infty,\infty]$ to itself is continuous, and it is a homeomorphism if $a\ne0$. The map $x\mapsto\infty\cdot x$ is continuous at every $x\ne0$ and not continuous at $0$.
1. For every integer $n\ge1$ the map $x\mapsto x^n$ is a strictly increasing homeomorphism of $[0,\infty]$ onto itself.

:::

:::{prf:proof}
(1) Multiplication is continuous on the open set $\mathbb{R}\times\mathbb{R}$. Let $x=\infty$ and $y>0$. Choose a real number $b$ with $0<b<y$. For every real number $a>0$, if $x'>\frac ab$ and $y'>b$, then $x'y'>a$. So multiplication is continuous at $(\infty,y)$ by {prf:ref}`thm-extended-real-topology`(3). The other points with an infinite coordinate and without the coordinate $0$ are reduced to this case by $xy=yx$, $(-x)y=-(xy)=x(-y)$, and {prf:ref}`thm-extended-addition`(3). By (2) multiplication is not continuous at the four exceptional points.

(2) For $c\in\mathbb{R}$ take $x_n=\frac cn$ and $y_n=n$ with $n\ge1$, and for $c=\pm\infty$ take $x_n=\pm\frac1n$ and $y_n=n^2$. By symmetry and by changes of signs the same holds at the other three points.

(3) For $a\in\mathbb{R}$, $a\ne0$, the map is continuous by (1), and its inverse is $x\mapsto\frac1a\,x$. For $a=0$ it is constant. The map $x\mapsto\infty\cdot x$ has the value $\infty$ for $x>0$, the value $-\infty$ for $x<0$, and the value $0$ at $0$.

(4) The map is strictly increasing on $[0,\infty]$, and by the intermediate value theorem it maps $[0,\infty)$ onto $[0,\infty)$. So it is an automorphism of the ordered set $[0,\infty]$, and hence a homeomorphism.
:::

:::{prf:proposition} Inversion and truncated subtraction
:label: prop-extended-inversion

1. The map $x\mapsto\frac1x$ is a strictly decreasing homeomorphism of $[0,\infty]$ onto itself.
1. For $x,y\in[0,\infty]$ let $x\ominus y$ be the least element $z$ of $[0,\infty]$ with $x\le y+z$. So $x\ominus y=x-y$ if $y<\infty$ and $y\le x$, and $x\ominus y=0$ if $x\le y$. The map $(x,y)\mapsto x\ominus y$ from $[0,\infty]\times[0,\infty]$ to $[0,\infty]$ is continuous at every point except $(\infty,\infty)$, and it has no limit there.

:::

:::{prf:proof}
(1) The map is strictly decreasing and its own inverse, so it maps open rays to open rays.

(2) The formulas for $x\ominus y$ follow from the definition. On the open set $[0,\infty)\times[0,\infty)$ we have $x\ominus y=\max(x-y,0)$, and this is continuous. Let $y<\infty$ and $a\in\mathbb{R}$, $a\ge0$. If $x'>a+y+1$ and $y'<y+1$, then $x'\ominus y'>a$. So the map is continuous at $(\infty,y)$, where it has the value $\infty$. Let $x<\infty$. If $x'<x+1$ and $y'>x+1$, then $x'\ominus y'=0$. So the map is continuous at $(x,\infty)$, where it has the value $0$. For every real number $c\ge0$ the sequences $x_n=n+c$ and $y_n=n$ converge to $\infty$, and $x_n\ominus y_n=c$. So there is no limit at $(\infty,\infty)$.
:::

:::{prf:theorem} Limits superior of sums and products
:label: thm-limsup-sums-products

Let $\mathcal{F}$ be a proper filter on a set $I$, and let $f$ and $g$ be maps from $I$ to $[-\infty,\infty]$. All limits are taken along $\mathcal{F}$.

1. We have $\limsup(-f)=-\liminf f$ and $\liminf(-f)=-\limsup f$.
1. Suppose that the sum $f(i)+g(i)$ is defined for every $i\in I$. Then
   $$
   \limsup f+\liminf g\le\limsup(f+g)\le\limsup f+\limsup g,
   $$
   where the first inequality holds if the sum on the left is defined, and the second if the sum on the right is defined. In the same way $\liminf f+\liminf g\le\liminf(f+g)\le\limsup f+\liminf g$, whenever the sums on the left and on the right are defined.
1. Suppose moreover that $g$ has a limit $c$ along $\mathcal{F}$. Then $\limsup(f+g)=\limsup f+c$ and $\liminf(f+g)=\liminf f+c$ whenever the sums on the right are defined.
1. Let $f$ and $g$ have values in $[0,\infty]$. Then
   $$
   \limsup f\cdot\liminf g\le\limsup(fg)\le\limsup f\cdot\limsup g,
   $$
   where the second inequality holds if the product on the right is not a product of $0$ and $\infty$. If $g$ has a limit $c$ along $\mathcal{F}$ and $\limsup f\cdot c$ is not a product of $0$ and $\infty$, then $\limsup(fg)=\limsup f\cdot c$.
1. If $f$ has values in $[0,\infty]$, then $\limsup\frac1f=\frac1{\liminf f}$ and $\liminf\frac1f=\frac1{\limsup f}$.

:::

:::{prf:proof}
For $M\in\mathcal{F}$ let $f(M)=\{f(i):i\in M\}$. By definition $\limsup f=\inf_M\sup f(M)$ and $\liminf f=\sup_M\inf f(M)$. So, if $a>\limsup f$, there is $M\in\mathcal{F}$ with $f(i)<a$ for all $i\in M$. If $a<\limsup f$, then for every $M\in\mathcal{F}$ there is $i\in M$ with $f(i)>a$. If $a<\liminf f$, there is $M\in\mathcal{F}$ with $f(i)>a$ for all $i\in M$.

(1) and (5) The maps $x\mapsto-x$ of $[-\infty,\infty]$ and $x\mapsto\frac1x$ of $[0,\infty]$ are decreasing bijections with decreasing inverses, so they exchange suprema and infima.

(2) Let $u=\limsup f$ and $v=\limsup g$, and let $u+v$ be defined. If $u+v=\infty$, there is nothing to prove. Otherwise $u<\infty$ and $v<\infty$. Let $c$ be a real number with $c>u+v$. There are real numbers $a>u$ and $b>v$ with $a+b\le c$. There are $M,N\in\mathcal{F}$ with $f<a$ on $M$ and $g<b$ on $N$. On $M\cap N\in\mathcal{F}$ we have $f+g<c$, so $\limsup(f+g)\le c$. This proves the second inequality.

Let $w=\liminf g$, and let $u+w$ be defined. If $u+w=-\infty$, there is nothing to prove. Otherwise $u>-\infty$ and $w>-\infty$. Let $c$ be a real number with $c<u+w$. There are real numbers $a<u$ and $b<w$ with $a+b\ge c$. There is $N\in\mathcal{F}$ with $g>b$ on $N$. For every $M\in\mathcal{F}$ there is $i\in M\cap N$ with $f(i)>a$, and then $f(i)+g(i)>c$. So $\sup\{f(i)+g(i):i\in M\}>c$ for every $M\in\mathcal{F}$, and $\limsup(f+g)\ge c$. This proves the first inequality. The inequalities for the limits inferior follow by (1), applied to $-f$ and $-g$, with $f$ and $g$ exchanged.

(3) By {prf:ref}`thm-limsup-cluster-points`(2) we have $\liminf g=c=\limsup g$. So the claims follow from (2).

(4) Let $u=\limsup f$, $v=\limsup g$, and $w=\liminf g$. For the second inequality we may assume that $uv<\infty$. Since $uv$ is not a product of $0$ and $\infty$, we have $u<\infty$ and $v<\infty$. Let $c>uv$ be a real number. There are real numbers $a>u$ and $b>v$ with $ab\le c$, and as in (2) there is a set in $\mathcal{F}$ on which $fg\le ab\le c$. For the first inequality we may assume that $uw>0$, so $u>0$ and $w>0$. Let $c$ be a real number with $0<c<uw$. There are real numbers $a$ and $b$ with $0<a<u$, $0<b<w$, and $ab\ge c$, and as in (2) every set in $\mathcal{F}$ contains an element $i$ with $f(i)g(i)>ab\ge c$. The last claim follows as in (3).
:::

:::{prf:proposition} Extended pseudometrics as continuous functions
:label: prop-extended-distance

Let $X$ be a set with an extended pseudometric $d\colon X\times X\to[0,\infty]$ and the topology of $d$.

1. Let $C\in[0,\infty)$, and let $f\colon X\to[0,\infty]$ be a function with $f(x)\le f(y)+C\,d(x,y)$ for all $x,y\in X$. Then $f$ is continuous.
1. The function $d\colon X\times X\to[0,\infty]$ is continuous.
1. A sequence $(x_n)_{n\in\mathbb{N}}$ in $X$ converges to $x\in X$ if and only if $d(x_n,x)\to0$ in $[0,\infty]$. It is a Cauchy sequence for the pseudometric $\min(1,d)$ if and only if there is a sequence $(b_n)$ in $[0,\infty]$ with $b_n\to0$ and $d(x_n,x_m)\le b_k$ for all $n,m\ge k$ in $\mathbb{N}$.
1. Let $x\in X$ and $r\in[0,\infty]$. The restriction of $d$ to the ball $B(x,r)=\{y\in X:d(x,y)<r\}$ is a pseudometric with finite values, and its topology is the subspace topology of $B(x,r)$.
1. Let $Y$ be a set with an extended pseudometric $e$ and the topology of $e$, let $f\colon X\to Y$ be continuous, $S\subseteq X$, and $C\in[0,\infty)$. If $e(f(x),f(y))\le C\,d(x,y)$ for all $x,y\in S$, then this holds for all $x,y\in\overline{S}$.

:::

:::{prf:proof}
(1) Let $x\in X$. The set $U=\{y\in X:d(x,y)<\infty\}$ is an open neighbourhood of $x$. If $f(x)=\infty$, then $f(y)=\infty$ for all $y\in U$, because $f(x)\le f(y)+C\,d(x,y)$. If $f(x)<\infty$, then $f(y)<\infty$ and $|f(x)-f(y)|\le C\,d(x,y)$ for all $y\in U$, because the condition is symmetric in $x$ and $y$. In both cases $f$ is continuous at $x$.

(2) On $X\times X$ consider the extended pseudometric $e((x,y),(x',y'))=\max(d(x,x'),d(y,y'))$. Its balls are the products of balls with the same radius, so its topology is the product topology. By the triangle inequality $d(x,y)\le d(x',y')+d(x,x')+d(y,y')\le d(x',y')+2\,e((x,y),(x',y'))$. So the claim follows from (1).

(3) The sets $[0,\varepsilon)$ with $\varepsilon>0$ form a fundamental system of neighbourhoods of $0$ in $[0,\infty]$, so $d(x_n,x)\to0$ means that for every $\varepsilon>0$ we have $d(x_n,x)<\varepsilon$ for all sufficiently large $n$. Let $(x_n)$ be a Cauchy sequence for $\min(1,d)$, and let $b_k=\sup\{d(x_n,x_m):n,m\ge k\}$. For $0<\varepsilon<1$ there is $k$ with $d(x_n,x_m)<\varepsilon$ for all $n,m\ge k$, so $b_l\le\varepsilon$ for all $l\ge k$. Hence $b_k\to0$. The converse is clear.

(4) For $y,z\in B(x,r)$ we have $d(y,z)\le d(y,x)+d(x,z)<\infty$. For $y\in B(x,r)$ the balls of the restriction with centre $y$ are the intersections of $B(x,r)$ with the balls of $X$ with centre $y$.

(5) Let $(x,y)\in\overline{S}\times\overline{S}$. Suppose that $e(f(x),f(y))>C\,d(x,y)$. There is a real number $c$ with $e(f(x),f(y))>c>C\,d(x,y)$. By (2) and {prf:ref}`thm-extended-multiplication`(3) the functions $(x',y')\mapsto e(f(x'),f(y'))$ and $(x',y')\mapsto C\,d(x',y')$ on $X\times X$ are continuous. So there are neighbourhoods $U$ of $x$ and $V$ of $y$ with $e(f(x'),f(y'))>c>C\,d(x',y')$ for all $x'\in U$ and $y'\in V$. This is a contradiction, because $U$ and $V$ contain points of $S$.
:::

:::{prf:example}
:label: ex-extended-real-numbers

1. Let $f(n)=(-1)^n$ and $g(n)=-f(n)$ for $n\in\mathbb{N}$. Then $\limsup(f+g)=0$, but $\limsup f+\limsup g=2$ and $\limsup f+\liminf g=0$. If $f(n)=1+(-1)^n$ and $g(n)=1-(-1)^n$, then $fg=0$, but $\limsup f\cdot\limsup g=4$. So the second inequalities in {prf:ref}`thm-limsup-sums-products`(2) and (4) can be strict.
1. Let $f(n)=\frac1{n+1}$ and $g(n)=n+1$ for $n\in\mathbb{N}$. Then $\limsup(fg)=1$, although $\limsup f\cdot\limsup g=0\cdot\infty=0$. So the condition in {prf:ref}`thm-limsup-sums-products`(4) cannot be omitted.
1. The map $n\mapsto\frac1{n+1}$ from $\overline{\mathbb{N}}$ to $\mathbb{R}$, with the value $0$ at $\infty$, is continuous by {prf:ref}`prop-extended-natural-numbers`(3). It is injective and $\overline{\mathbb{N}}$ is compact, so it is an embedding. Its image is a convergent sequence together with its limit.
1. Let $X$ be the set of all functions $\mathbb{R}\to\mathbb{R}$ with the extended metric $d(f,g)=\sup_{t\in\mathbb{R}}|f(t)-g(t)|$. By {prf:ref}`prop-extended-distance`(1), with $C=1$, the function $f\mapsto\sup_{t\in\mathbb{R}}|f(t)|$ from $X$ to $[0,\infty]$ is continuous. So the bounded functions, where it is finite, form an open set. This set is also closed, because $d(f,g)=\infty$ if $f$ is bounded and $g$ is not.

:::

% history

The extended real line is defined in Chapter IV, §4, no. 2, Definition 1 of {cite}`Bourbaki1989`
as an ordered set with the topology generated by the open intervals. The purpose given there is
that a homeomorphism of $\mathbb{R}$ onto a bounded open interval should extend to a homeomorphism
onto the closed interval; this is Chapter IV, §4, no. 2, Proposition 2 of {cite}`Bourbaki1989`,
and compactness and connectedness follow from it (Chapter IV, §4, no. 2, Propositions 3 and 5 of
{cite}`Bourbaki1989`). The extension of addition and multiplication by continuity, and the points
at which no limit exists, are Chapter IV, §4, no. 3, Propositions 7 and 8 of {cite}`Bourbaki1989`.
There the product of $0$ and $\pm\infty$ is not defined. The convention that it is $0$ is used on
this page, as in measure theory and in Mathlib.

The largest of the limits of a sequence occurs in Chapter VI, §2, Theorem 1 of {cite}`Cauchy1821`,
in a criterion for the convergence of series with positive terms. The rules for the limits
superior of sums, products, and inverses are Chapter IV, §5, no. 7, Proposition 13 and Corollary 1
of {cite}`Bourbaki1989`, and the rule for $-f$ is Chapter IV, §5, no. 6, formula (13) of
{cite}`Bourbaki1989`.

% formalisation-note

In Mathlib the extended real numbers, the interval $[0,\infty]$, and the extended natural numbers are the types `EReal`, `ENNReal`, and `ENat`. Their topologies are treated in the files `Topology/Order/Real.lean` and `Topology/Instances/ENNReal/Lemmas.lean`, `EReal/Lemmas.lean`, `ENat.lean`, and `ENNReal/ENatENNReal.lean`. Mathlib defines all sums in `EReal`, with the value $-\infty$ for $\infty+(-\infty)$. Distances with values in $[0,\infty]$ are a part of the data of every pseudometric space in Mathlib.
