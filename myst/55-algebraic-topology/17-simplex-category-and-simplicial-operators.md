(sec-simplex-category-and-simplicial-operators)=
# The simplex category and simplicial operators

The simplex category describes how to take faces and repeat vertices in a simplicial set.
Its maps act on simplices in the opposite direction. The injection that skips just the index $i$
gives a face operator $d_i$, and the surjection that identifies just the indices $i$ and $i+1$
gives a degeneracy operator $s_i$.

For example, repeating a vertex $v$ gives an edge $s_0v$ with both endpoints equal to $v$.
Repeating the first vertex of an edge $e$ gives a triangle $s_0e$. Deleting either copy
recovers $e$, whereas deleting the last vertex leaves a repeated vertex. Thus

$$
d_0s_0e=d_1s_0e=e,\qquad d_2s_0e=s_0d_1e.
$$

The corresponding identities between operators hold for simplicial objects in any category, since they express
equalities of maps between finite ordered sets.

This page contains the following statements.

* {prf:ref}`def-simplex-category` describes the objects and maps of the simplex category.
* {prf:ref}`def-simplex-category-generators` gives the cofaces and codegeneracies.
* {prf:ref}`prop-simplex-category-image-factorisation` factors a map through its ordered image.
* {prf:ref}`prop-simplex-category-generated-by-cofaces-and-codegeneracies` expresses every map as a composite of the generators.
* {prf:ref}`def-simplicial-object` gives the face and degeneracy operators of a simplicial object.
* {prf:ref}`prop-simplicial-identities` gives the simplicial identities.

:::{prf:definition} The simplex category
:label: def-simplex-category

The *simplex category* $\Delta$ has as objects the ordered sets $[n]=\{0,\ldots,n\}$ for integers $n\geq 0$.
Its morphisms $\theta\colon[m]\to[n]$ are the monotone maps, those for which $a\leq b$ implies
$\theta(a)\leq\theta(b)$. Identities and composition are those of functions.
:::

:::{prf:definition} Cofaces and codegeneracies
:label: def-simplex-category-generators

For $n\geq 1$ and $0\leq i\leq n$, the $i$-th *coface* $\delta_i\colon[n-1]\to[n]$ in $\Delta$
is the increasing injection omitting $i$ used in {prf:ref}`def-simplicial-set`.
For $n\geq 0$ and $0\leq i\leq n$, the $i$-th *codegeneracy* $\sigma_i\colon[n+1]\to[n]$
is the monotone surjection identifying $i$ and $i+1$. Explicitly,

$$
\delta_i(t)=
\begin{cases}t & t<i,\\ t+1 & t\geq i,\end{cases}
\qquad
\sigma_i(t)=
\begin{cases}t & t\leq i,\\ t-1 & t>i.\end{cases}
$$

:::

:::{prf:proposition} Image factorisation in the simplex category
:label: prop-simplex-category-image-factorisation

Every morphism $\theta\colon[m]\to[n]$ in $\Delta$ factors uniquely as

$$
[m]\xrightarrow{p}[r]\xrightarrow{u}[n]
$$

with $p$ surjective and $u$ injective. In $\Delta$ the epimorphisms are exactly the surjections
and the monomorphisms are exactly the injections.
:::

:::{prf:proof}
List the distinct values of $\theta$ as $a_0<\cdots<a_r$. The list is nonempty since $[m]$ contains $0$.
Set $u(j)=a_j$ and let $p(t)$ be the index of $\theta(t)$ in this list.
Both maps are monotone. In any such factorisation $u$ has image $\theta([m])$ by surjectivity of $p$,
so it must be this increasing enumeration. This determines $r$, $u$, and then $p$.

Surjections cancel on the right and injections on the left, as for functions.
If $\theta$ misses $j\in[n]$, the two maps $[n]\to[1]$ which take the value $1$ on
$\{t:t\geq j\}$ and $\{t:t>j\}$, respectively, and $0$ elsewhere, are distinct and monotone.
Their composites with $\theta$ agree, so $\theta$ is not epic. If $\theta$ takes the same value
at two distinct points, the two maps $[0]\to[m]$ selecting those points show that $\theta$ is not monic.
:::

:::{prf:proposition} Generators of the simplex category
:label: prop-simplex-category-generated-by-cofaces-and-codegeneracies

In $\Delta$ every injection is a composite of cofaces and every surjection is a composite of codegeneracies.
Together the cofaces and codegeneracies generate all morphisms, with the empty composite giving the identity.
:::

:::{prf:proof}
For an injection $u\colon[m]\to[n]$ with $m<n$, choose $i$ outside its image.
The coface $\delta_i$ identifies $[n-1]$ in order with $[n]\setminus\{i\}$, so
$u=\delta_i\circ u'$ for an injection $u'\colon[m]\to[n-1]$.
For a surjection $p\colon[m]\to[n]$ with $m>n$, some value occurs at least twice and, by monotonicity,
occurs at consecutive indices $i$ and $i+1$. Removing one of these two occurrences from the list
of values gives a monotone surjection $p'\colon[m-1]\to[n]$ with $p=p'\circ\sigma_i$.
In either case the difference between the sizes of the two ordered sets decreases by one.
At equal sizes a monotone injection or surjection is the identity. The general assertion now follows
from {prf:ref}`prop-simplex-category-image-factorisation`.
:::

:::{prf:definition} Simplicial objects, faces, and degeneracies
:label: def-simplicial-object

A *simplicial object* in a category $\mathcal C$ is a functor $X\colon\Delta^{\mathrm{op}}\to\mathcal C$.
Morphisms of simplicial objects are natural transformations. Write $X_n=X([n])$ and
$\theta^*\colon X_n\to X_m$ for the morphism induced by $\theta\colon[m]\to[n]$, so that
$(\theta\circ\eta)^*=\eta^*\circ\theta^*$ for $\eta\colon[\ell]\to[m]$.
For $0\leq i\leq n$ the *face* and *degeneracy* operators are

$$
d_i^n=\delta_i^*\colon X_n\to X_{n-1}\quad(n\geq1),\qquad
s_i^n=\sigma_i^*\colon X_n\to X_{n+1}\quad(n\geq0).
$$

We omit the degree $n$ when it is clear from the domain.
In $\mathbf{Set}$ these objects and morphisms are the simplicial sets and simplicial maps of
{prf:ref}`def-simplicial-set`.
:::

:::{prf:proposition} Simplicial identities
:label: prop-simplicial-identities

Let $X$ be a simplicial object in a category $\mathcal C$. On $X_n$ its operators satisfy

$$
\begin{aligned}
d_i d_j &= d_{j-1}d_i &&(n\geq2,\ 0\leq i<j\leq n),\\
s_i s_j &= s_{j+1}s_i &&(n\geq0,\ 0\leq i\leq j\leq n).
\end{aligned}
$$

For $n\geq0$, $0\leq i\leq n+1$, and $0\leq j\leq n$, they satisfy

$$
d_i s_j =
\begin{cases}
s_{j-1}d_i & i<j,\\
\mathrm{id}_{X_n} & i=j\ \text{or}\ i=j+1,\\
s_j d_{i-1} & i>j+1.
\end{cases}
$$

Products denote composition, with the rightmost map applied first.
:::

:::{prf:proof}
Record a map $\theta\colon[m]\to[n]$ by its list of values. Precomposing with $\delta_i$ deletes the
entry in position $i$, counting from zero, and precomposing with $\sigma_i$ repeats that entry.
Starting with the list $0,\ldots,n$, these operations calculate the ordinal map inducing any
composite of faces and degeneracies, in the order in which the operators are applied.
Indeed, applying an operator induced by $\eta$ after $\theta^*$ gives $(\theta\circ\eta)^*$.

Deleting $j$ and then $i<j$ removes the same entries as deleting $i$ and then the entry now at $j-1$.
Repeating $j$ and then $i<j$ gives two copies of each of $i$ and $j$, as does repeating $i$ and then
the entry now at $j+1$. For $i=j$ the two procedures both give three copies of $j$.
Finally, after repeating $j$, deletion at $j$ or $j+1$ restores the original list.
Deletion at $i<j$ removes the original $i$ and leaves the repeated entry starting at position $j-1$.
Deletion at $i>j+1$ removes the original $i-1$ and leaves the repeated entry starting at $j$.
Thus the ordinal maps agree in each case, and applying $X$ gives the identities.
:::

% history

In 1950 Eilenberg and Zilber took precomposition of singular simplices with maps induced by
monotone maps of finite ordered sets as a model for what they called a complete semi-simplicial
complex. They required the operators to respect identities and reverse the order of composition,
and recovered the face operators by omitting one index
(Section 8, pp. 507–508, (8.1)–(8.2) of {cite}`EilenbergZilber1950`).

The formulation for an arbitrary category follows the Stacks Project
(Definition 14.2.1, Lemmas 14.2.2–14.2.3, Definition 14.3.1, and Lemma 14.3.2(1) of {cite}`StacksProject`).
Lurie uses the unique factorisation into a surjection followed by an injection in his proof
of a presentation of the simplex category by generators and relations
(proof of Proposition 1.1.2.14 of {cite}`Kerodon`).

% formalisation-note

In the `AlgebraicTopology` folder of Mathlib, Johan Commelin, Kim Morrison, and Adam Topaz
define the simplex category in `SimplexCategory/Defs.lean` and prove the simplicial identities
in `SimplicialObject/Basic.lean`. With Joël Riou they give the cofaces, the codegeneracies,
and the image factorisation in `SimplexCategory/Basic.lean`. In the same folder,
Riou expresses generation by cofaces and codegeneracies through induction on morphisms
in `MorphismProperty.lean`. The linked declarations cover all the statements on this page.
The calculation for a repeated edge in the opening is not formalised separately here.
