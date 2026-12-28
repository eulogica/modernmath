(sec-cech-nerves)=
# Extra degeneracies and Čech nerves

An augmented simplicial object with an extra degeneracy is homotopy equivalent to the object that it is augmented to. The Čech nerve of a morphism consists of the iterated fibre products of its source, and it has an extra degeneracy if the morphism has a section.

For example, let $(U_i)_{i\in I}$ be an open cover of a topological space $S$, and let $X$ be the disjoint union of the sets $U_i$ with the map $X\to S$ that is the inclusion on each $U_i$. The fibre product $X\times_SX$ is the disjoint union of the intersections $U_i\cap U_j$, and $X\times_SX\times_SX$ is the disjoint union of the triple intersections. These spaces form a simplicial space, the Čech nerve of the cover. Its faces are inclusions of intersections, which forget one of the sets.

This page contains the following statements.

* {prf:ref}`def-augmented-simplicial-object` introduces augmented simplicial objects, and {prf:ref}`def-extra-degeneracy` introduces extra degeneracies.
* {prf:ref}`thm-extra-degeneracy-homotopy` derives a homotopy equivalence from an extra degeneracy, and {prf:ref}`prop-extra-degeneracy-contraction` derives a contraction of the augmented chain complex.
* {prf:ref}`prop-extra-degeneracy-nerve` gives extra degeneracies for nerves of categories with an initial object, in particular for the standard simplices.
* {prf:ref}`def-cech-nerve` introduces the Čech nerve, and {prf:ref}`prop-cech-nerve-adjunction` gives its universal property.
* {prf:ref}`prop-cech-nerve-section` constructs an extra degeneracy from a section, and {prf:ref}`cor-cech-complex-sets` proves that the Čech complexes of a surjective map of sets are exact.

We use the notation of [](#sec-simplex-category-and-simplicial-operators) for simplicial objects, with the faces $d_i$ and the degeneracies $s_i$.

## Augmentations and extra degeneracies

:::{prf:definition} Augmented simplicial objects
:label: def-augmented-simplicial-object

Let $X$ be a simplicial object of a category $\mathcal C$. An *augmentation* of $X$ is a morphism $\varepsilon\colon X_0\to X_{-1}$ to an object $X_{-1}$ of $\mathcal C$ with $\varepsilon d_0=\varepsilon d_1$ on $X_1$. We then speak of the *augmented simplicial object* $\varepsilon\colon X\to X_{-1}$. A *morphism* from it to an augmented simplicial object $\varepsilon'\colon Y\to Y_{-1}$ consists of a morphism $f\colon X\to Y$ of simplicial objects and a morphism $f_{-1}\colon X_{-1}\to Y_{-1}$ with $f_{-1}\varepsilon=\varepsilon'f_0$.

For an object $S$ of $\mathcal C$ the *constant simplicial object* $\underline S$ has $\underline S_n=S$ for all $n$, and all its operators are the identity. Let $\varepsilon\colon X\to X_{-1}$ be an augmented simplicial object. For $n\geq0$ all the composites $\varepsilon\alpha^*\colon X_n\to X_{-1}$ with $\alpha\colon[0]\to[n]$ are equal. Indeed for $a<b$ in $[n]$ the map $\gamma\colon[1]\to[n]$ with the values $a$ and $b$ gives $\varepsilon(\gamma\delta_1)^*=\varepsilon d_1\gamma^*=\varepsilon d_0\gamma^*=\varepsilon(\gamma\delta_0)^*$. We denote this composite by $\varepsilon_n$. The morphisms $\varepsilon_n$ form a morphism from $X$ to $\underline{X_{-1}}$. Every morphism from $X$ to a constant simplicial object comes from exactly one augmentation in this way.
:::

:::{prf:definition} Extra degeneracy
:label: def-extra-degeneracy

Let $\varepsilon\colon X\to X_{-1}$ be an augmented simplicial object of a category $\mathcal C$. An *extra degeneracy* of it is a family of morphisms $e_n\colon X_n\to X_{n+1}$ for $n\geq-1$ such that

$$
\begin{aligned}
\varepsilon e_{-1}&=\mathrm{id},&d_0e_n&=\mathrm{id}&&(n\geq0),\\
d_1e_0&=e_{-1}\varepsilon,&d_{i+1}e_n&=e_{n-1}d_i&&(n\geq1,\ 0\leq i\leq n),\\
&&s_{i+1}e_n&=e_{n+1}s_i&&(n\geq0,\ 0\leq i\leq n).
\end{aligned}
$$
:::

This extra degeneracy belongs to the first vertex. If one reverses the order of all the sets $[n]$, then it becomes an extra degeneracy that belongs to the last vertex. In weaker definitions the equations with the degeneracies $s_i$ are not required, and in stronger ones $s_0e_n=e_{n+1}e_n$ is required too.

:::{prf:theorem} An extra degeneracy gives a homotopy equivalence
:label: thm-extra-degeneracy-homotopy

Let $\varepsilon\colon X\to X_{-1}$ be an augmented simplicial object of a category $\mathcal C$ with an extra degeneracy $(e_n)$.

1. If $F\colon\mathcal C\to\mathcal D$ is a functor, then the morphisms $F(e_n)$ are an extra degeneracy of $F(\varepsilon)\colon F\circ X\to F(X_{-1})$.
1. The morphisms $s_0^ne_{-1}\colon X_{-1}\to X_n$ form a morphism $\varrho\colon\underline{X_{-1}}\to X$ of simplicial objects, and its composite with $X\to\underline{X_{-1}}$ is the identity of $\underline{X_{-1}}$.
1. The morphisms

   $$
   h_i=s_0^i\,e_{n-i}\,d_0^i\colon X_n\to X_{n+1}\qquad(n\geq0,\ 0\leq i\leq n)
   $$

   form a combinatorial homotopy from the composite $X\to\underline{X_{-1}}\xrightarrow{\varrho}X$ to the identity of $X$.
1. If $X$ is a simplicial set, then the simplicial map $X\to\underline{X_{-1}}$ is a homotopy equivalence.

:::

:::{prf:proof}
(1) A functor preserves equations between composites and identities.

(2) The composite $s_0^n\colon X_0\to X_n$ is $\kappa_n^*$ for the unique map $\kappa_n\colon[n]\to[0]$. For $\theta\colon[m]\to[n]$ we have $\theta^*\kappa_n^*e_{-1}=(\kappa_n\theta)^*e_{-1}=\kappa_m^*e_{-1}$. So $\varrho$ is a morphism of simplicial objects. For any $\alpha\colon[0]\to[n]$ we have $\varepsilon_n\varrho_n=\varepsilon\alpha^*\kappa_n^*e_{-1}=\varepsilon e_{-1}=\mathrm{id}$.

(3) The simplicial identities of {prf:ref}`prop-simplicial-identities` give the following equations for iterated operators by induction. For $j\geq0$ we have

$$
\begin{aligned}
d_0^jd_i&=d_0^{j+1}&&(0\leq i\leq j),&d_0^jd_i&=d_{i-j}d_0^j&&(i\geq j),\\
d_0^{j+1}s_i&=d_0^j&&(0\leq i\leq j),&d_0^js_i&=s_{i-j}d_0^j&&(i\geq j),\\
d_is_0^{j+1}&=s_0^j&&(0\leq i\leq j+1),&d_is_0^j&=s_0^jd_{i-j}&&(i>j),\\
s_is_0^j&=s_0^{j+1}&&(0\leq i\leq j),&s_is_0^j&=s_0^js_{i-j}&&(i\geq j).
\end{aligned}
$$

We check the conditions of {prf:ref}`def-combinatorial-homotopy` on $X_n$ and leave out the degree of $e$. First $d_0h_0=d_0e=\mathrm{id}$, and

$$
d_{n+1}h_n=d_{n+1}s_0^ned_0^n=s_0^nd_1e_0d_0^n=s_0^ne_{-1}\varepsilon d_0^n=\varrho_n\varepsilon_n.
$$

Next let $0\leq i\leq n+1$ and $0\leq j\leq n$. If $i<j$, then

$$
d_ih_j=d_is_0^jed_0^j=s_0^{j-1}ed_0^j=s_0^{j-1}ed_0^{j-1}d_i=h_{j-1}d_i.
$$

If $i=j\geq1$, then $d_jh_j=s_0^{j-1}ed_0^j$, and this is equal to

$$
d_jh_{j-1}=d_js_0^{j-1}ed_0^{j-1}=s_0^{j-1}d_1ed_0^{j-1}=s_0^{j-1}ed_0d_0^{j-1}.
$$

Here $d_1e=ed_0$ is applied in degree $n-j+1\geq1$. If $i>j+1$, then

$$
d_ih_j=s_0^jd_{i-j}ed_0^j=s_0^jed_{i-j-1}d_0^j=s_0^jed_0^jd_{i-1}=h_jd_{i-1}.
$$

For the degeneracies let $0\leq i\leq n+1$. If $i\leq j$, then $s_ih_j=s_0^{j+1}ed_0^j=s_0^{j+1}ed_0^{j+1}s_i=h_{j+1}s_i$. If $i>j$, then

$$
s_ih_j=s_0^js_{i-j}ed_0^j=s_0^jes_{i-j-1}d_0^j=s_0^jed_0^js_{i-1}=h_js_{i-1}.
$$

(4) By (3) and {prf:ref}`prop-combinatorial-homotopy-prism` the composite $X\to\underline{X_{-1}}\to X$ is homotopic to the identity of $X$. By (2) the other composite is the identity.
:::

:::{prf:proposition} Contraction of the augmented complex
:label: prop-extra-degeneracy-contraction

Let $\varepsilon\colon X\to X_{-1}$ be an augmented simplicial object of a preadditive category with an extra degeneracy $(e_n)$. Consider the complex

$$
\cdots\to X_2\xrightarrow{\partial_2}X_1\xrightarrow{\partial_1}X_0\xrightarrow{\ \varepsilon\ }X_{-1}\to0,\qquad\partial_n=\sum_{i=0}^n(-1)^id_i,
$$

in degrees $n\geq-1$. The morphisms $e_n$ are a contraction of it. So $\varepsilon$ is a chain homotopy equivalence from the alternating face map complex $K(X)$ to the complex with $X_{-1}$ in degree $0$ and with $0$ in all other degrees. If the category is abelian, the sequence is exact.
:::

:::{prf:proof}
Since $\varepsilon\partial_1=\varepsilon d_0-\varepsilon d_1=0$, the sequence is a complex. We have $\varepsilon e_{-1}=\mathrm{id}$ and $\partial_1e_0=d_0e_0-d_1e_0=\mathrm{id}-e_{-1}\varepsilon$. For $n\geq1$ we have

$$
\partial_{n+1}e_n=d_0e_n-\sum_{i=0}^n(-1)^id_{i+1}e_n=\mathrm{id}-e_{n-1}\partial_n.
$$

So the morphisms $e_n$ are a contraction. These equations also say that $e_{-1}$, as a chain map from the complex with $X_{-1}$ in degree $0$ to $K(X)$, satisfies $\varepsilon e_{-1}=\mathrm{id}$, and that $(e_n)_{n\geq0}$ is a chain homotopy from the identity of $K(X)$ to $e_{-1}\varepsilon$. If the category is abelian, the restriction of the identity to the kernel of a differential factors through the image of the next differential, so the sequence is exact.
:::

:::{prf:proposition} Nerves of categories with an initial object
:label: prop-extra-degeneracy-nerve

Let $\mathcal C$ be a small category with an initial object $c$. Then the nerve $N\mathcal C$ with the augmentation to a one-point set has the extra degeneracy with $e_{-1}=c$ that maps an $n$-simplex $x_0\to x_1\to\cdots\to x_n$ to the $(n+1)$-simplex

$$
c\to x_0\to x_1\to\cdots\to x_n .
$$

In particular for every $n\geq0$ the standard simplex $\Delta[n]$ has an extra degeneracy. It maps $\theta\colon[m]\to[n]$ to the map $[m+1]\to[n]$ with $0\mapsto0$ and $i+1\mapsto\theta(i)$.
:::

:::{prf:proof}
The $0$-th face of the $(n+1)$-simplex in question is $x_0\to\cdots\to x_n$. The $(i+1)$-st face or degeneracy of it is obtained if one applies the $i$-th face or degeneracy to $x_0\to\cdots\to x_n$ and then puts $c$ in front. For the first face with $n\geq1$ this holds because the composite $c\to x_0\to x_1$ is the unique morphism $c\to x_1$. For $n=0$ the first face of $c\to x_0$ is $c$. The standard simplex $\Delta[n]$ is the nerve of the ordered set $[n]$, in which $0$ is an initial object.
:::

## Čech nerves

:::{prf:definition} Čech nerve
:label: def-cech-nerve

Let $f\colon X\to S$ be a morphism of a category $\mathcal C$ such that for every $n\geq0$ the fibre product

$$
\check C(f)_n=X\times_SX\times_S\cdots\times_SX
$$

of $n+1$ copies of $X$ over $S$ exists. Let $p_0,\dots,p_n\colon\check C(f)_n\to X$ be the projections, so $fp_0=\dots=fp_n$. For a morphism $\theta\colon[m]\to[n]$ of $\Delta$ let $\theta^*\colon\check C(f)_n\to\check C(f)_m$ be the morphism with $p_i\theta^*=p_{\theta(i)}$ for $0\leq i\leq m$. These objects and morphisms form a simplicial object $\check C(f)$, and $f\colon\check C(f)_0=X\to S$ is an augmentation of it. The augmented simplicial object $\check C(f)\to S$ is the *Čech nerve* of $f$.

In the category of sets, $\check C(f)_n$ is the set of the families $(x_0,\dots,x_n)$ of elements of $X$ with $f(x_0)=\dots=f(x_n)$, and $\theta^*(x_0,\dots,x_n)=(x_{\theta(0)},\dots,x_{\theta(m)})$. So the face $d_i$ omits $x_i$, and the degeneracy $s_i$ repeats $x_i$.
:::

:::{prf:proposition} Universal property of the Čech nerve
:label: prop-cech-nerve-adjunction

Let $f\colon X\to S$ be a morphism as in {prf:ref}`def-cech-nerve`, and let $\varepsilon\colon Y\to Y_{-1}$ be an augmented simplicial object of $\mathcal C$. The rule $(g_n)_{n\geq-1}\mapsto(g_0,g_{-1})$ is a bijection from the set of the morphisms from $Y\to Y_{-1}$ to $\check C(f)\to S$ onto the set of the pairs of morphisms $g_0\colon Y_0\to X$ and $g_{-1}\colon Y_{-1}\to S$ with $fg_0=g_{-1}\varepsilon$.

So if $\mathcal C$ has fibre products, then $f\mapsto(\check C(f)\to S)$ is a functor from the category of the morphisms of $\mathcal C$, with the commutative squares as morphisms, to the category of augmented simplicial objects of $\mathcal C$, and it is right adjoint to the functor $(Y\to Y_{-1})\mapsto(\varepsilon\colon Y_0\to Y_{-1})$.
:::

:::{prf:proof}
For $0\leq i\leq n$ let $\alpha_i\colon[0]\to[n]$ be the map with the value $i$. Then $p_i=\alpha_i^*\colon\check C(f)_n\to X$. Let $(g_n)$ be a morphism of augmented simplicial objects. Then $p_ig_n=\alpha_i^*g_n=g_0\alpha_i^*$ for $0\leq i\leq n$. So $g_n$ is determined by $g_0$, and the rule is injective.

Conversely let $g_0$ and $g_{-1}$ be given with $fg_0=g_{-1}\varepsilon$. For $n\geq0$ and $0\leq i\leq n$ we have $fg_0\alpha_i^*=g_{-1}\varepsilon\alpha_i^*=g_{-1}\varepsilon_n$, which does not depend on $i$. So there is a unique morphism $g_n\colon Y_n\to\check C(f)_n$ with $p_ig_n=g_0\alpha_i^*$ for all $i$, and for $n=0$ it is the given morphism. For $\theta\colon[m]\to[n]$ and $0\leq i\leq m$ we have $p_i\theta^*g_n=p_{\theta(i)}g_n=g_0\alpha_{\theta(i)}^*=g_0\alpha_i^*\theta^*=p_ig_m\theta^*$. Hence $\theta^*g_n=g_m\theta^*$, and $(g_n)$ is a morphism of augmented simplicial objects.

The bijection is natural in $Y\to Y_{-1}$. So it determines the functor $f\mapsto(\check C(f)\to S)$ and the adjunction.
:::

:::{prf:proposition} Sections give extra degeneracies
:label: prop-cech-nerve-section

Let $f\colon X\to S$ be a morphism as in {prf:ref}`def-cech-nerve`. The augmented simplicial object $\check C(f)\to S$ has an extra degeneracy if and only if there is a morphism $g\colon S\to X$ with $fg=\mathrm{id}_S$. For such a morphism $g$ one obtains an extra degeneracy with $e_{-1}=g$, where $e_n\colon\check C(f)_n\to\check C(f)_{n+1}$ is given by

$$
p_0e_n=gfp_0\qquad\text{and}\qquad p_{i+1}e_n=p_i\quad(0\leq i\leq n).
$$

In the category of sets this is $e_n(x_0,\dots,x_n)=(gf(x_0),x_0,\dots,x_n)$.
:::

:::{prf:proof}
If $(e_n)$ is an extra degeneracy, then $fe_{-1}=\mathrm{id}_S$. Conversely let $fg=\mathrm{id}_S$. Since $fgfp_0=fp_0$, there is a morphism $e_n$ as in the statement. We check the conditions by composition with the projections. We have $p_id_0e_n=p_{i+1}e_n=p_i$, so $d_0e_n=\mathrm{id}$. On $\check C(f)_0=X$ we have $d_1e_0=p_0e_0=gf$. Let $\theta\colon[m]\to[n]$ be a morphism of $\Delta$, and let $\theta'\colon[m+1]\to[n+1]$ be the map with $\theta'(0)=0$ and $\theta'(i+1)=\theta(i)+1$. Then $p_0\theta'^*e_n=p_0e_n=gfp_0$ and $p_{i+1}\theta'^*e_n=p_{\theta(i)+1}e_n=p_{\theta(i)}$, and also $p_0e_m\theta^*=gfp_0\theta^*=gfp_{\theta(0)}=gfp_0$ and $p_{i+1}e_m\theta^*=p_i\theta^*=p_{\theta(i)}$. So $\theta'^*e_n=e_m\theta^*$. For $\theta=\delta_i$ we have $\theta'=\delta_{i+1}$, and for $\theta=\sigma_i$ we have $\theta'=\sigma_{i+1}$. These are the remaining conditions.
:::

:::{prf:corollary} Čech complexes of a surjective map of sets
:label: cor-cech-complex-sets

Let $f\colon X\to S$ be a surjective map of sets, let $X_n$ be the set of the families $(x_0,\dots,x_n)$ in $X$ with $f(x_0)=\dots=f(x_n)$, and let $M$ be an abelian group. For a set $T$ let $M[T]$ be the group of the finite formal sums of elements of $T$ with coefficients in $M$, and let $M^T$ be the group of all functions $T\to M$. The sequences

$$
\begin{aligned}
&\cdots\to M[X_2]\to M[X_1]\to M[X_0]\to M[S]\to0\qquad\text{and}\\
&0\to M^S\to M^{X_0}\to M^{X_1}\to M^{X_2}\to\cdots
\end{aligned}
$$

are exact. Here $M[X_n]\to M[X_{n-1}]$ is $\sum_{i=0}^n(-1)^id_i$, where $d_i$ omits $x_i$, and $M^{X_{n-1}}\to M^{X_n}$ maps $\varphi$ to $\sum_{i=0}^n(-1)^i\varphi\circ d_i$. The maps $M[X_0]\to M[S]$ and $M^S\to M^{X_0}$ are induced by $f$.
:::

:::{prf:proof}
A surjective map of sets has a section, so by {prf:ref}`prop-cech-nerve-section` the Čech nerve of $f$ has an extra degeneracy. The rule $T\mapsto M[T]$ is a functor from sets to abelian groups, and $T\mapsto M^T$ is a functor from sets to the opposite category of the category of abelian groups. By {prf:ref}`thm-extra-degeneracy-homotopy`(1) both functors preserve the extra degeneracy. By {prf:ref}`prop-extra-degeneracy-contraction` both sequences are exact.
:::

For a nonempty set $X$ and the map from $X$ to a one-point set, {prf:ref}`cor-cech-complex-sets` with $M=\mathbb Z$ gives the exact sequence

$$
\cdots\to\mathbb Z[X\times X\times X]\to\mathbb Z[X\times X]\to\mathbb Z[X]\to\mathbb Z\to0 .
$$

If $X$ is a group $G$, this is the standard resolution of {prf:ref}`def-standard-resolution`.

% history

Goerss and Jardine define simplicial sets with an extra degeneracy and prove that such a set is
homotopy equivalent to the discrete set of its components. Their example is the nerve of the
category that belongs to the action of a group on itself (Section III.5 of
{cite}`GoerssJardine2009`). Weibel treats the augmented objects with an operator on the side of
the last or of the first vertex, and attributes the exactness of their complexes to Gersten
(Section 8.4.6 and Exercise 8.4.6 of {cite}`Weibel1994`). Riehl treats augmented simplicial
objects with extra degeneracies in general categories, with the example of the categories that
have a terminal object (Section 4.5 of {cite}`Riehl2014`). The Stacks project proves that the
Čech nerve of a morphism with a section is homotopy equivalent to a constant simplicial object
(Tag 019P of {cite}`StacksProject`), and describes the morphisms into a Čech nerve (Tag 018I
of {cite}`StacksProject`).

Lurie uses Čech nerves of morphisms in $\infty$-categories (Section 6.1.2 of
{cite}`Lurie2009`). In Kerodon an augmented simplicial object is called split if it has an extra
degeneracy that also satisfies $s_0e_n=e_{n+1}e_n$, and the Čech nerve of a morphism is
characterised by its universal property (Sections 10.1.5 and 10.1.6 of {cite}`Kerodon`).

% formalisation-note

In Mathlib, extra degeneracies are treated in the file `AlgebraicTopology/ExtraDegeneracy` by Joël Riou, together with the examples of the standard simplices and of the Čech nerve of a morphism with a section. Čech nerves and their universal property are in the file `AlgebraicTopology/CechNerve` by Adam Topaz.
