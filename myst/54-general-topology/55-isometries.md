(sec-isometries)=
# Isometries and similarities

A map between pseudometric spaces is isometric if it preserves all distances, and it is a dilation if it multiplies all distances by the same positive number ({prf:ref}`def-isometric-map`). Bijective isometric maps are isometries, and bijective dilations are
similarities; those of a space onto itself form groups ({prf:ref}`prop-isometry-group` and {prf:ref}`prop-dilations`). Every metric space is isometric to a subset of a space of bounded functions with the supremum metric
({prf:ref}`thm-kuratowski-embedding`). Families of points with the same distances are congruent, and families with proportional distances are similar ({prf:ref}`def-congruent-families`).

The topology of the group of isometries of a Polish metric space is treated in the part on topological groups. Linear isometries of normed spaces are treated in the part on functional analysis.

:::{prf:definition} Isometry, dilation, similarity
:label: def-isometric-map

Let $X$ and $Y$ be pseudometric spaces and $f\colon X\to Y$ a map.

1. The map $f$ is *isometric* if $d(f(x),f(x'))=d(x,x')$ for all $x,x'\in X$. It is an
   *isometry* if it is isometric and bijective, and $X$ and $Y$ are *isometric* if there is
   an isometry $X\to Y$. Elsewhere the isometric maps are called isometries, and the
   isometries are called isometries onto.
1. The map $f$ is a *dilation* of *ratio* $r$, for a real number $r>0$, if
   $d(f(x),f(x'))=r\,d(x,x')$ for all $x,x'\in X$. A *similarity* is a bijective dilation.

:::

:::{prf:proposition} Isometric maps
:label: prop-isometric-maps

Let $X$, $Y$, and $Z$ be pseudometric spaces and $f\colon X\to Y$ an isometric map.

1. The map $f$ is $1$-Lipschitz and $1$-antilipschitz. It is uniformly continuous and inducing. If $X$ is a metric space, $f$ is an embedding; if moreover $X$ is complete and $Y$ is a metric space, $f$ is a closed embedding.
1. If $g\colon Y\to Z$ is isometric, so is $g\circ f$. If $h\colon Y\to X$ is a map with $f(h(y))=y$ for all $y\in Y$, then $h$ is isometric.
1. For $x\in X$ and $r\in\mathbb{R}$ the inverse images under $f$ of $B(f(x),r)$, $B[f(x),r]$, and $S(f(x),r)$ are $B(x,r)$, $B[x,r]$, and $S(x,r)$. For $A\subseteq X$ we have $\operatorname{diam}f(A)=\operatorname{diam}A$.
1. A map $g$ from a topological space $T$ to $X$ is continuous if and only if $f\circ g$ is continuous, and a sequence $(x_n)$ in $X$ converges to $x$ if and only if $(f(x_n))$ converges to $f(x)$.
1. Let $(f_i\colon X_i\to Y_i)_{i\in I}$ be a finite nonempty family of isometric maps. The map $(x_i)\mapsto(f_i(x_i))$ from $\prod_{i\in I}X_i$ to $\prod_{i\in I}Y_i$ is isometric for the maximum pseudometrics.

:::

:::{prf:proof}
(1) The first claim is clear, and the others follow from {prf:ref}`prop-lipschitz-maps`(1) and {prf:ref}`prop-antilipschitz-maps`(4) and (5).

(2) The first claim is clear, and $d(h(y),h(y'))=d(f(h(y)),f(h(y')))=d(y,y')$.

(3) and (5) follow from the definitions.

(4) The first claim follows from (1) and {prf:ref}`prop-embeddings`(1), and the second one from $d(f(x_n),f(x))=d(x_n,x)$ and {prf:ref}`prop-metric-convergence`(1).
:::

:::{prf:proposition} Isometry groups
:label: prop-isometry-group

Every isometry $X\to Y$ of pseudometric spaces is a homeomorphism, and its inverse is an isometry. The isometries of a pseudometric space $X$ onto itself form a group under composition, which is denoted by $\operatorname{Isom}(X)$.
:::

:::{prf:proof}
By {prf:ref}`prop-isometric-maps`(2) the inverse of an isometry and the composite of two isometries are isometries, and isometric maps are continuous by {prf:ref}`prop-isometric-maps`(1).
:::

:::{prf:theorem} Kuratowski embedding
:label: thm-kuratowski-embedding

Let $X$ be a pseudometric space, $x_0\in X$, and $(a_i)_{i\in I}$ a family of points whose set is dense in $X$. For $x\in X$ let $\Phi(x)$ be the function $i\mapsto d(x,a_i)-d(x_0,a_i)$ on $I$. Then $\Phi$ is an isometric map from $X$ to the metric
space $\ell^\infty(I)$ of bounded functions $u\colon I\to\mathbb{R}$, with $d(u,v)=\sup_{i\in I}|u(i)-v(i)|$.

So every metric space $X$ is isometric to a subset of $\ell^\infty(X)$, and every separable metric space is isometric to a subset of $\ell^\infty(\mathbb{N})$.
:::

:::{prf:proof}
Let $x,x'\in X$. For $i\in I$ we have $|\Phi(x)(i)|\le d(x,x_0)$ and $|\Phi(x)(i)-\Phi(x')(i)|=|d(x,a_i)-d(x',a_i)|\le d(x,x')$ ({prf:ref}`prop-distance-function`(1)). So $\Phi(x)$ is bounded and $d(\Phi(x),\Phi(x'))\le d(x,x')$. Conversely let
$\varepsilon>0$. There is $i\in I$ with $d(x,a_i)<\varepsilon$ ({prf:ref}`prop-metric-convergence`(2)), and
$$
\Phi(x')(i)-\Phi(x)(i)=d(x',a_i)-d(x,a_i)\ge d(x,x')-2d(x,a_i)>d(x,x')-2\varepsilon.
$$
Hence $d(\Phi(x),\Phi(x'))\ge d(x,x')$, and $\Phi$ is isometric.

If $X$ is a metric space, $\Phi$ is injective ({prf:ref}`prop-isometric-maps`(1)), so it is an isometry of $X$ onto its image. For the last claims take the family of all points of $X$, and a sequence of points whose set is dense in $X$. The empty space is
isometric to the empty subset.
:::

:::{prf:proposition} Dilations
:label: prop-dilations

Let $X$, $Y$, and $Z$ be pseudometric spaces and $f\colon X\to Y$ a dilation of ratio $r$.

1. The map $f$ is $r$-Lipschitz and $r^{-1}$-antilipschitz. So it is uniformly continuous and inducing. If $X$ is a metric space, $f$ is an embedding; if moreover $X$ is complete and $Y$ is a metric space, $f$ is a closed embedding.
1. If $A\subseteq X$, then $\operatorname{diam}f(A)=r\operatorname{diam}A$. For $x\in X$ and $s\in\mathbb{R}$ the map $f$ sends $B(x,s)$, $B[x,s]$, and $S(x,s)$ into $B(f(x),rs)$, $B[f(x),rs]$, and $S(f(x),rs)$.
1. If there are $x,x'\in X$ with $d(x,x')\ne0$, then $f$ has only one ratio. If $g\colon Y\to Z$ is a dilation of ratio $s$, then $g\circ f$ is a dilation of ratio $sr$.
1. If $f$ is a similarity, then $f^{-1}$ is a similarity of ratio $r^{-1}$. The similarities of $X$ onto itself form a group under composition. If there are $x,x'\in X$ with $d(x,x')\ne0$, the ratio is a homomorphism from this group to the multiplicative group of
   the positive real numbers, and its kernel is $\operatorname{Isom}(X)$.

:::

:::{prf:proof}
(1) The first claim is clear, and the others follow from {prf:ref}`prop-lipschitz-maps`(1) and {prf:ref}`prop-antilipschitz-maps`(4) and (5).

(2) follows from the definitions.

(3) If $d(x,x')\ne0$, then $r=d(f(x),f(x'))/d(x,x')$. The second claim is clear.

(4) Let $x,x'\in X$, $y=f(x)$, and $y'=f(x')$. Then $d(f^{-1}(y),f^{-1}(y'))=d(x,x')=r^{-1}d(y,y')$. This is the first claim, because $f$ is surjective. The other claims follow from it and from (3), because the similarities of ratio $1$ are the isometries.
:::

:::{prf:definition} Congruent and similar families
:label: def-congruent-families

Let $X$ and $Y$ be pseudometric spaces, and let $(v_i)_{i\in I}$ and $(w_i)_{i\in I}$ be families of points of $X$ and of $Y$ with the same index set. The families are *congruent* if $d(v_i,v_j)=d(w_i,w_j)$ for all $i,j\in I$. They are *similar* if there
is a real number $r>0$ with $d(v_i,v_j)=r\,d(w_i,w_j)$ for all $i,j\in I$.
:::

:::{prf:proposition} Congruent and similar families
:label: prop-congruent-families

Let $X$, $Y$, and $Z$ be pseudometric spaces and $I$ a set.

1. Congruence and similarity are equivalence relations between families with index set $I$ in pseudometric spaces. Congruent families are similar.
1. If $(v_i)_{i\in I}$ and $(w_i)_{i\in I}$ are congruent, then so are $(v_{s(j)})_{j\in J}$ and $(w_{s(j)})_{j\in J}$ for every map $s\colon J\to I$. The same holds for similar families.
1. Let $(v_i)_{i\in I}$ be a family in $X$. If $f\colon X\to Z$ is isometric, then $(f(v_i))_{i\in I}$ is congruent to $(v_i)_{i\in I}$. If $f$ is a dilation, then $(f(v_i))_{i\in I}$ is similar to $(v_i)_{i\in I}$.
1. Let $a,b,c\in X$ and $a',b',c'\in Y$ with $d(a,b)\ne0$ and $d(a',b')\ne0$. If $d(a,b)\,d(b',c')=d(b,c)\,d(a',b')$ and $d(a,b)\,d(c',a')=d(c,a)\,d(a',b')$, then the triples $(a,b,c)$ and $(a',b',c')$ are similar.

:::

:::{prf:proof}
(1) Similarity is symmetric, because $d(v_i,v_j)=r\,d(w_i,w_j)$ implies $d(w_i,w_j)=r^{-1}d(v_i,v_j)$, and it is transitive, because the factors are multiplied. The other claims are clear. (2) and (3) follow from the definitions.

(4) Let $r=d(a,b)/d(a',b')$. Then $d(a,b)=r\,d(a',b')$, and the two conditions say that $d(b,c)=r\,d(b',c')$ and $d(c,a)=r\,d(c',a')$.
:::

:::{prf:example}
:label: ex-isometries

1. The isometric maps $\mathbb{R}\to\mathbb{R}$ are the maps $x\mapsto a+x$ and $x\mapsto a-x$ with $a\in\mathbb{R}$. For let $f$ be isometric. We may subtract $f(0)$ and assume that $f(0)=0$. Then $|f(1)|=1$, and we may replace $f$ by $-f$ and assume that
   $f(1)=1$. For $x\in\mathbb{R}$ now $|f(x)|=|x|$ and $|f(x)-1|=|x-1|$. So $f(x)\in\{x,-x\}$, and $f(x)=-x$ is only possible if $|x+1|=|x-1|$, that is, if $x=0$. It follows that the dilations $\mathbb{R}\to\mathbb{R}$ of ratio $r$ are the maps $x\mapsto a\pm rx$, and
   that every dilation $\mathbb{R}\to\mathbb{R}$ is a similarity.
1. The map $x\mapsto x+1$ from $[0,\infty)$ to itself is isometric, but it is not an isometry.
1. Let $X$ and $Y$ be metric spaces. Two families $(v_i)_{i\in I}$ in $X$ and $(w_i)_{i\in I}$ in $Y$ are congruent if and only if there is an isometry $\varphi$ from the subspace $\{v_i:i\in I\}$ onto the subspace $\{w_i:i\in I\}$ with $\varphi(v_i)=w_i$ for all
   $i\in I$. For if the families are congruent, then $v_i=v_j$ holds if and only if $w_i=w_j$, so the map $\varphi$ is well defined.

:::

% history

Fréchet showed in 1910 that every separable metric space is isometric to a subset of the space
of bounded sequences (pp. 161–162 of {cite}`Frechet1910`). In 1935 Kuratowski used the distances
to all points of the space, and proved that every bounded metric space is isometric to a subset
of the normed space of real functions on it {cite:p}`Kuratowski1935`. In
{prf:ref}`thm-kuratowski-embedding` the distances to a fixed point are subtracted, so that the
functions are bounded also when the space is not. The corresponding result for separable Banach
spaces and linear maps is {prf:ref}`thm-banach-mazur-universal`.

The definitions follow Bridson and Haefliger (Chapter I.1 of {cite}`BridsonHaefliger1999`).
Engelking calls the isometric maps of metric spaces isometries, and the isometries of this
section isometries onto (Section 4.1, p. 253 of {cite}`Engelking1989`). For metric spaces the
embedding is in the book of Benyamini and Lindenstrauss (Lemma 1.1(i) of
{cite}`BenyaminiLindenstrauss2000`). Congruent and similar families are treated as in Mathlib.

% formalisation-note

The statements are formalised in Mathlib, in the files `Isometry.lean`, by Sébastien Gouëzel, `Dilation.lean`, by Hanting Zhang, `DilationEquiv.lean`, by Yury Kudryashov, `Congruence.lean` and `Similarity.lean`, by
Jovan Gerbscheid and Newell Jensen, and `Kuratowski.lean`, by Sébastien Gouëzel, all in the folder `Topology/MetricSpace`.
