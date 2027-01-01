(sec-filtered-categories)=
# Filtered categories

A category is filtered if every finite diagram in it has a cone under it. For example, the finite subsets of a set, ordered by inclusion, form a filtered category, because any finite number of
them lie in their union. Colimits indexed by filtered categories generalise increasing unions, and in the category of sets they commute with finite limits.

Filtered categories ({prf:ref}`def-filtered`) occur in this area as shapes of colimits. The page describes how to recognise and to construct them, how to replace them by directed
ordered sets, and how the commutation of colimits with limits characterises them.

This page contains the following statements.

* {prf:ref}`prop-filtered-characterisations` gives equivalent descriptions of filtered categories.
* {prf:ref}`prop-filtered-constructions` describes constructions of filtered categories.
* {prf:ref}`prop-filtered-connected` characterises filtered categories by final diagonal functors.
* {prf:ref}`thm-filtered-small-subcategory` finds small filtered subcategories.
* {prf:ref}`thm-filtered-directed-set` replaces a small filtered category by a directed ordered set.
* {prf:ref}`prop-filtered-countable-sequence` replaces a countable filtered category by a sequence.
* {prf:ref}`thm-filtered-commutation` characterises filtered categories by the commutation of colimits with finite limits.
* {prf:ref}`cor-filtered-commutation-algebraic` extends the commutation to categories such as that of groups.
* {prf:ref}`thm-filtered-comma-final` describes filtered comma categories.
* {prf:ref}`def-finally-small` describes finally small categories.
* {prf:ref}`prop-finally-small-filtered` characterises finally small filtered categories.
* {prf:ref}`thm-filtered-colimits-products` compares products of filtered colimits with filtered colimits of products.
* {prf:ref}`ex-filtered-categories` describes some categories that are filtered and some that are not.

A category is *finite* if it has finitely many morphisms. A category $\mathcal J$ is *cofiltered* if $\mathcal J^{\mathrm{op}}$ is filtered, that is, if every finite diagram in $\mathcal J$ has a cone over it.
A *directed set* is an ordered set that is filtered as a category. In other words, it is nonempty, and any two of its elements have a common upper bound.

:::{prf:proposition} Descriptions of filtered categories
:label: prop-filtered-characterisations

For a category $\mathcal J$ the following conditions are equivalent.

1. The category $\mathcal J$ is filtered.
1. The category $\mathcal J$ has an object. For any two objects $i$ and $j$ there are an object $k$ and morphisms $i\to k$ and $j\to k$. For any two morphisms $\alpha,\beta\colon i\to j$ there is a morphism $\gamma\colon j\to k$ with
   $\gamma\alpha=\gamma\beta$.
1. For every finite set $O$ of objects and every finite set $M$ of morphisms between objects of $O$, there are an object $k$ and morphisms $t_i\colon i\to k$, for $i\in O$, such that $t_j\alpha=t_i$ for every $\alpha\colon i\to j$ in $M$.

If $\mathcal J$ is locally small, they are also equivalent to the following condition: for every functor $D\colon\mathcal I\to\mathcal J$ on a finite category there is an object $k$ such that the set $\lim_{i}\mathcal J(Di,k)$ is nonempty, where the limit is taken over $\mathcal I^{\mathrm{op}}$.
:::

:::{prf:proof}
Let $\mathcal J$ be filtered. The empty diagram, the diagram that consists of two objects, and the diagram that consists of two parallel morphisms are finite. Cones under them give the three properties of the second condition.

Assume the second condition, and let $O$ and $M$ be as in the third. If $O$ is empty, any object $k$ will do. In general, combining objects two by two gives an object $k_0$ with morphisms $s_i\colon i\to k_0$ for $i\in O$. Let $\alpha_1,\dots,\alpha_n$ be the
elements of $M$, with $\alpha_m\colon i_m\to j_m$. Choose morphisms $\gamma_m\colon k_{m-1}\to k_m$ one after the other, such that $\gamma_m$ has the same composite with the two morphisms

$$
\gamma_{m-1}\cdots\gamma_1s_{j_m}\alpha_m\quad\text{and}\quad\gamma_{m-1}\cdots\gamma_1s_{i_m}
$$

from $i_m$ to $k_{m-1}$. Then the object $k_n$ and the morphisms $t_i=\gamma_n\cdots\gamma_1s_i$ satisfy $t_{j}\alpha=t_i$ for all $\alpha\colon i\to j$ in $M$.

Assume the third condition, and let $D\colon\mathcal I\to\mathcal J$ be a finite diagram. Apply the condition to the set of the objects $Di$ and the set of the morphisms $D\alpha$. The morphisms $t_{Di}$ form a cone under $D$. So
$\mathcal J$ is filtered.

By the description of limits of sets in {prf:ref}`ex-limits`, an element of $\lim_i\mathcal J(Di,k)$ is a family of morphisms $t_i\colon Di\to k$ with $t_j\circ D\alpha=t_i$ for every $\alpha\colon i\to j$, that is, a cone under $D$ with nadir $k$. So the
last condition is the definition of a filtered category.
:::

:::{prf:proposition} Constructions of filtered categories
:label: prop-filtered-constructions

1. A category with a terminal object is filtered. A category that has colimits of all finite diagrams is filtered.
1. A product $\prod_{a\in A}\mathcal J_a$ of a family of filtered categories is filtered.
1. If $\mathcal J$ is filtered and $j$ is an object of $\mathcal J$, then the category $j/\mathcal J$ of objects under $j$ is filtered, and the forgetful functor $j/\mathcal J\to\mathcal J$ is final.
1. Let $\mathcal J$ be filtered. If a functor $\mathcal J\to\mathcal D$ has a left adjoint, then $\mathcal D$ is filtered. In particular, a category that is equivalent to a filtered category is filtered.

:::

:::{prf:proof}
The morphisms to a terminal object form a cone under every diagram, and a colimit cone is a cone. This proves the first part.

For the second part use the second condition of {prf:ref}`prop-filtered-characterisations`. Objects, and morphisms that make two given morphisms equal, can be chosen in each factor.

For the third part, let $(k,u)$ and $(k',u')$ be objects of $j/\mathcal J$, with $u\colon j\to k$ and $u'\colon j\to k'$. Choose morphisms $\alpha\colon k\to l$ and $\alpha'\colon k'\to l$, and a morphism $\gamma\colon l\to m$ with
$\gamma\alpha u=\gamma\alpha'u'$. Then $\gamma\alpha$ and $\gamma\alpha'$ are morphisms from the given objects to $(m,\gamma\alpha u)$. If $\alpha,\beta\colon(k,u)\to(k',u')$ are morphisms and $\gamma\colon k'\to l$ satisfies $\gamma\alpha=\gamma\beta$, then $\gamma$ is a
morphism from $(k',u')$ to $(l,\gamma u')$. Finally, $(j,1_j)$ is an object. So $j/\mathcal J$ is filtered. To see that the forgetful functor is final, use {prf:ref}`thm-final-functor-filtered`. For an object $d$ of $\mathcal J$ choose
$d\to l$ and $j\to l$; then $d$ has a morphism to the image of an object. For $s,s'\colon d\to k$ and an object $(k,u)$, choose $\gamma\colon k\to l$ with $\gamma s=\gamma s'$. It is a morphism $(k,u)\to(l,\gamma u)$.

A functor that has a left adjoint is final by {prf:ref}`prop-final-examples`, and the target of a final functor on a filtered category is filtered by {prf:ref}`thm-final-functor-filtered`. An equivalence has a left adjoint.
:::

:::{prf:proposition} Diagonal functors of filtered categories
:label: prop-filtered-connected

Let $\mathcal J$ be a category. For a finite category $\mathcal I$ let $\Delta\colon\mathcal J\to\mathcal J^{\mathcal I}$ be the functor that sends an object to the constant diagram at it. Then $\mathcal J$ is filtered if and only if $\Delta$ is final for every finite category
$\mathcal I$. In particular, a filtered category is connected, and the functor $\mathcal J\to\mathcal J\times\mathcal J$ with $j\mapsto(j,j)$ is final if $\mathcal J$ is filtered.
:::

:::{prf:proof}
Let $D\colon\mathcal I\to\mathcal J$ be a finite diagram. An object of $D\downarrow\Delta$ is a cone under $D$. So if $\Delta$ is final, there is a cone under $D$.

Conversely, let $\mathcal J$ be filtered. There is a cone under $D$, so $D\downarrow\Delta$ has an object. Let $(\lambda_i\colon Di\to k)_i$ and $(\mu_i\colon Di\to l)_i$ be two cones under $D$. Choose morphisms $\alpha\colon k\to m$ and $\beta\colon l\to m$. As $\mathcal I$ has finitely many objects, the third
condition of {prf:ref}`prop-filtered-characterisations` gives a morphism $\gamma\colon m\to n$ with $\gamma\alpha\lambda_i=\gamma\beta\mu_i$ for all $i$. So $\gamma\alpha$ and $\gamma\beta$ are morphisms from the two cones to the same cone under $D$. Hence
$D\downarrow\Delta$ is connected, and $\Delta$ is final.

If $\mathcal I$ is empty, then $\mathcal J^{\mathcal I}$ has one object and one morphism, and $\Delta$ is final if and only if $\mathcal J$ is connected ({prf:ref}`prop-final-examples`). If $\mathcal I$ has two objects and only identities, then $\Delta$ is the functor $j\mapsto(j,j)$.
:::

:::{prf:theorem} Small filtered subcategories
:label: thm-filtered-small-subcategory

Let $\mathcal J$ be a locally small filtered category. Every set $S$ of objects of $\mathcal J$ is contained in the set of objects of a small full subcategory of $\mathcal J$ that is filtered.
:::

:::{prf:proof}
For a set $T$ of objects of $\mathcal J$ define a set $T'\supseteq T$ as follows. For all $i,j\in T$ choose an object $k$ that receives morphisms from $i$ and from $j$, and for all $i,j\in T$ and all $\alpha,\beta\in\mathcal J(i,j)$ choose an object $k$ for which there is a morphism
$\gamma\colon j\to k$ with $\gamma\alpha=\gamma\beta$. Let $T'$ consist of the elements of $T$ and of the chosen objects. It is a set, because $\mathcal J$ is locally small.

Let $S_0$ consist of the elements of $S$ and of one more object of $\mathcal J$, and let $S_{n+1}=S_n'$. Any finite number of elements of $S_\infty=\bigcup_nS_n$ lie in one $S_n$. So the full subcategory on $S_\infty$ satisfies the second condition of
{prf:ref}`prop-filtered-characterisations`.
:::

:::{prf:theorem} Directed sets and filtered categories
:label: thm-filtered-directed-set

For every small filtered category $\mathcal J$ there are a directed set $P$, in which every element has only finitely many smaller elements, and a final functor $P\to\mathcal J$. Consequently, a category that has colimits of all diagrams indexed by directed sets has all small filtered
colimits, and a functor on it that preserves the former preserves the latter.
:::

:::{prf:proof}
Let $\omega$ be the ordered set of natural numbers and $\mathcal K=\mathcal J\times\omega$, which is filtered by {prf:ref}`prop-filtered-constructions`. The projection $\mathcal K\to\mathcal J$ is final by {prf:ref}`thm-final-functor-filtered`. Indeed, $j$ is the image of $(j,0)$. For
$s,s'\colon d\to j$, a morphism $\gamma\colon j\to j'$ with $\gamma s=\gamma s'$ gives a morphism $(j,n)\to(j',n)$. By {prf:ref}`prop-final-composition` it suffices to find $P$ and a final functor $F\colon P\to\mathcal K$.

Let $P$ be the set of the triples $p=(O,M,t)$ of the following kind. The set $O$ is a finite set of objects of $\mathcal K$, and $M$ is a finite set of morphisms between objects of $O$. The object $t\in O$ is such that $M$ contains, for each $x\in O$, exactly one morphism
$m_x\colon x\to t$. Moreover $m_t=1_t$, and $m_yf=m_x$ for every $f\colon x\to y$ in $M$. For $p=(O,M,t)$ and $p'=(O',M',t')$ in $P$ let $p<p'$ if $O\subseteq O'$, $M\subseteq M'$, and $t'\notin O$. This relation is transitive, because $t''\notin O'$ implies $t''\notin O$. It is
irreflexive, because $t\in O$. So $P$ is an ordered set. An element $(O',M',t')$ has only finitely many smaller elements, since $O'$ and $M'$ have finitely many subsets.

Let $F(O,M,t)=t$. For $p<p'$ let $F(p<p')\colon t\to t'$ be the unique morphism $m'_t$ from $t$ to $t'$ in $M'$. If $p<p'<p''$, then $m'_t\in M''$, and so $m''_{t'}m'_t=m''_t$. Hence $F$ is a functor.

The following construction gives upper bounds. Let $O$ be a finite set of objects of $\mathcal K$ and $M$ a finite set of morphisms between them. By {prf:ref}`prop-filtered-characterisations` there are an object $e$ and morphisms $c_x\colon x\to e$, for $x\in O$, with
$c_yf=c_x$ for every $f\colon x\to y$ in $M$. As $\mathcal K=\mathcal J\times\omega$, the object $e$ can be moved along a morphism to an object that does not lie in $O$, namely by increasing its second coordinate. So let $e\notin O$. Then

$$
q=(O\cup\{e\},\;M\cup\{c_x:x\in O\}\cup\{1_e\},\;e)
$$

is an element of $P$, because $M$ contains no morphism to $e$.

For $p=(O_1,M_1,t_1)$ and $p'=(O_2,M_2,t_2)$ in $P$ apply this to $O=O_1\cup O_2$ and $M=M_1\cup M_2$. Then $p<q$ and $p'<q$. As $\mathcal K$ has an object $x$, the triple $(\{x\},\{1_x\},x)$ is an element of $P$. So $P$ is directed.

To see that $F$ is final, use {prf:ref}`thm-final-functor-filtered`. Every object $x$ is the value of $F$ at $(\{x\},\{1_x\},x)$. Let $p=(O_1,M_1,t)$ be in $P$ and $s,s'\colon d\to t$ two morphisms of $\mathcal K$. Apply the construction to $O=O_1\cup\{d\}$ and
$M=M_1\cup\{s,s'\}$. Then $p<q$, and $F(p<q)=c_t$ satisfies $c_ts=c_d=c_ts'$. So $F$ is final.

The last statement follows from {prf:ref}`thm-final-functor-colimits`.
:::

:::{prf:proposition} Countable filtered categories
:label: prop-filtered-countable-sequence

Let $\mathcal J$ be a filtered category with countably many morphisms. There is a final functor $\omega\to\mathcal J$ on the ordered set of natural numbers. In other words, there is a sequence $k_0\to k_1\to\cdots$ in $\mathcal J$ such that the colimit of every diagram on $\mathcal J$ is the
colimit of its restriction to the sequence.
:::

:::{prf:proof}
Let $f_0,f_1,\dots$ be a sequence that contains every morphism of $\mathcal J$, with $f_n\colon a_n\to b_n$. Let $k_0$ be any object. Let $O_0=\{k_0\}$ and $M_0=\{1_{k_0}\}$, and let $c^0_{k_0}=1_{k_0}$. For $n\geq1$ let

$$
O_n=O_{n-1}\cup\{k_{n-1},a_{n-1},b_{n-1}\},\qquad M_n=M_{n-1}\cup\{f_{n-1}\}\cup\{c^{n-1}_x:x\in O_{n-1}\},
$$

and use {prf:ref}`prop-filtered-characterisations` to choose an object $k_n$ and morphisms $c^n_x\colon x\to k_n$, for $x\in O_n$, with $c^n_yf=c^n_x$ for every $f\colon x\to y$ in $M_n$. The morphism $k_{n-1}\to k_n$ of the sequence is $c^n_{k_{n-1}}$. For $n<N$ the composite
$k_n\to\cdots\to k_N$ is $c^N_{k_n}$. This holds by induction on $N$, because $c^N_{k_{N-1}}\circ c^{N-1}_{k_n}=c^N_{k_n}$ if $n<N-1$, as $c^{N-1}_{k_n}\in M_N$.

The two conditions of {prf:ref}`thm-final-functor-filtered` hold. An object $d$ is equal to some $a_n$, since $1_d$ occurs in the sequence of morphisms, so it has the morphism $c^{n+1}_d$ to $k_{n+1}$. Let $s,s'\colon d\to k_n$ be equal to $f_i$ and to $f_{i'}$, and let $N$ be greater than $i$, $i'$, and $n$. Then
$c^N_{k_n}s=c^N_d=c^N_{k_n}s'$, and $c^N_{k_n}$ is the morphism $k_n\to k_N$ of the sequence. The statement on colimits is {prf:ref}`thm-final-functor-colimits`.
:::

:::{prf:theorem} Filtered categories and finite limits
:label: thm-filtered-commutation

For a small category $\mathcal J$ the following conditions are equivalent.

1. The category $\mathcal J$ is filtered.
1. Colimits over $\mathcal J$ commute with finite limits in the category of sets: for every finite category $\mathcal I$ and every functor $F\colon\mathcal I\times\mathcal J\to\mathbf{Set}$, the canonical map
   $\mathrm{colim}_j\lim_iF(i,j)\to\lim_i\mathrm{colim}_jF(i,j)$ is a bijection.
1. For every finite category $\mathcal I$ and every functor $F\colon\mathcal I\times\mathcal J\to\mathbf{Set}$, if the set $\lim_i\mathrm{colim}_jF(i,j)$ is nonempty, then so is $\mathrm{colim}_j\lim_iF(i,j)$.

:::

:::{prf:proof}
The first condition implies the second by {prf:ref}`thm-filtered-colimits-finite-limits`, and the second implies the third.

Assume the third condition, and let $D\colon\mathcal I\to\mathcal J$ be a finite diagram. Consider the functor

$$
F\colon\mathcal I^{\mathrm{op}}\times\mathcal J\to\mathbf{Set},\qquad F(i,j)=\mathcal J(Di,j).
$$

For an object $d$ of $\mathcal J$, the set $\mathrm{colim}_j\mathcal J(d,j)$ is the set of connected components of the category $d/\mathcal J$, by {prf:ref}`lem-hom-colimit-components` for the identity functor. This category has the initial object $(d,1_d)$, so it is connected, and the colimit has exactly one
element. So $\lim_i\mathrm{colim}_jF(i,j)$ is a limit of sets with one element, and it has one element. By the hypothesis, $\mathrm{colim}_j\lim_i\mathcal J(Di,j)$ is nonempty. Hence $\lim_i\mathcal J(Di,j)$ is nonempty for some object $j$, and $\mathcal J$ is filtered by
{prf:ref}`prop-filtered-characterisations`.
:::

:::{prf:corollary} Commutation in categories of sets with structure
:label: cor-filtered-commutation-algebraic

Let $\mathcal J$ be a small filtered category and let $\mathcal C$ be a category with finite limits and with colimits of all diagrams of shape $\mathcal J$. Suppose that there is a conservative functor $U\colon\mathcal C\to\mathbf{Set}$ that preserves these limits and colimits. Then colimits over $\mathcal J$ commute with
finite limits in $\mathcal C$.
:::

:::{prf:proof}
Let $F\colon\mathcal I\times\mathcal J\to\mathcal C$ be a functor on the product of a finite category with $\mathcal J$. As $U$ preserves the limits and colimits, it sends the canonical morphism $\mathrm{colim}_j\lim_iF(i,j)\to\lim_i\mathrm{colim}_jF(i,j)$ to the canonical map for $UF$. That map is a bijection by
{prf:ref}`thm-filtered-commutation`. Since $U$ is conservative, the canonical morphism is an isomorphism.
:::

:::{prf:theorem} Filtered comma categories
:label: thm-filtered-comma-final

1. Let $\mathcal J$ be a filtered category. A functor $K\colon\mathcal J\to\mathcal D$ is final if and only if the category $d\downarrow K$ is filtered for every object $d$ of $\mathcal D$.
1. Let $L\colon\mathcal A\to\mathcal D$ and $R\colon\mathcal B\to\mathcal D$ be functors on filtered categories such that for every object $a$ of $\mathcal A$ the category $La\downarrow R$ is filtered. By the first part, this holds if $R$ is final. Then the category $L\downarrow R$ is filtered, and its projections to
   $\mathcal A$ and to $\mathcal B$ are final.
1. Let $L\colon\mathcal A\to\mathcal D$ be a functor, and let $R\colon\mathcal B\to\mathcal D$ be a final functor on a filtered category such that $L\downarrow Rb$ is filtered for every object $b$ of $\mathcal B$. Then $\mathcal A$ is filtered.

:::

:::{prf:proof}
All parts use {prf:ref}`thm-final-functor-filtered` and the second condition of {prf:ref}`prop-filtered-characterisations`.

(1) A filtered category is connected by {prf:ref}`prop-filtered-connected`. So $K$ is final if all the categories $d\downarrow K$ are filtered. Conversely, let $K$ be final. The category $d\downarrow K$ has an object. For objects $(j,s)$ and $(k,r)$ choose
$\alpha\colon j\to l$ and $\beta\colon k\to l$, and then $\gamma\colon l\to m$ with $K(\gamma\alpha)\circ s=K(\gamma\beta)\circ r$. So both objects have a morphism to $(m,K(\gamma\alpha)\circ s)$. For parallel morphisms $\alpha,\beta\colon(j,s)\to(k,r)$ choose $\gamma\colon k\to l$ with
$\gamma\alpha=\gamma\beta$. It is a morphism from $(k,r)$ to $(l,K\gamma\circ r)$.

(2) Let $a$ be an object of $\mathcal A$. We use two properties. The first, called (i), is that there are an object $b$ of $\mathcal B$ and a morphism $La\to Rb$. It holds because the category $La\downarrow R$ is filtered, hence nonempty. The second, called (ii), is that for all $s,s'\colon La\to Rb$ there is a morphism $\gamma\colon b\to b'$ with $R\gamma\circ s=R\gamma\circ s'$.
Indeed, there are morphisms from $(b,s)$ and from $(b,s')$ to one object of $La\downarrow R$, that is, morphisms $\alpha,\beta\colon b\to b_1$ with $R\alpha\circ s=R\beta\circ s'$. A morphism $\delta\colon b_1\to b'$ with $\delta\alpha=\delta\beta$ exists because $\mathcal B$ is filtered, and $\gamma=\delta\alpha$ has the
required property. The rest of the proof uses only that $\mathcal A$ and $\mathcal B$ are filtered and the properties (i) and (ii).

First, let $(a,b,u)$ be an object of $L\downarrow R$, with $u\colon La\to Rb$, and let $\delta\colon a\to a'$ be a morphism of $\mathcal A$. There is a morphism of the form $(\delta,\varepsilon)\colon(a,b,u)\to(a',b',u')$. For choose $w\colon La'\to Rb_1$ by (i), and $\beta\colon b\to b_2$ and $\beta_1\colon b_1\to b_2$.
By (ii) there is $\gamma\colon b_2\to b'$ with $R(\gamma\beta)\circ u=R(\gamma\beta_1)\circ w\circ L\delta$. Put $\varepsilon=\gamma\beta$ and $u'=R(\gamma\beta_1)\circ w$.

The category $L\downarrow R$ has an object, because $\mathcal A$ has one and by (i). Let $(a_1,b_1,u_1)$ and $(a_2,b_2,u_2)$ be two objects of it. Choose morphisms $a_1\to a$ and $a_2\to a$. By the first step, both objects have morphisms to objects with first component $a$, so let $a_1=a_2=a$ and let the
morphisms of $\mathcal A$ below be $1_a$. Choose $\beta_1\colon b_1\to b$ and $\beta_2\colon b_2\to b$ and, by (ii), a morphism $\gamma\colon b\to b'$ with $R(\gamma\beta_1)\circ u_1=R(\gamma\beta_2)\circ u_2$. This composite defines an object of $L\downarrow R$ that receives morphisms from both.

Let $(\alpha,\beta)$ and $(\alpha',\beta')$ be two morphisms from $(a,b,u)$ to $(a_1,b_1,u_1)$. Choose $\delta\colon a_1\to a_2$ with $\delta\alpha=\delta\alpha'$ and a morphism $(\delta,\varepsilon)$ from $(a_1,b_1,u_1)$ to an object $(a_2,b_2,u_2)$. Choose $\gamma\colon b_2\to b_3$ with $\gamma\varepsilon\beta=\gamma\varepsilon\beta'$. Then
$(\delta,\gamma\varepsilon)$ is a morphism to $(a_2,b_3,R\gamma\circ u_2)$ that has the same composite with the two given morphisms. So $L\downarrow R$ is filtered.

The projection to $\mathcal A$ is final. Every object $a$ is the image of an object, by (i). For $s,s'\colon d\to a$ and an object $(a,b,u)$ choose $\delta\colon a\to a'$ with $\delta s=\delta s'$. By the first step, $\delta$ is the image of a morphism with domain $(a,b,u)$. The projection to $\mathcal B$ is final too. For an
object $b$ choose an object $(a,b_1,u)$ and morphisms $\beta\colon b\to b_2$ and $\beta_1\colon b_1\to b_2$. Then $\beta$ is a morphism to the image of $(a,b_2,R\beta_1\circ u)$. For $s,s'\colon d\to b$ and an object $(a,b,u)$ choose $\gamma\colon b\to b'$ with $\gamma s=\gamma s'$. It is the image of the morphism $(1_a,\gamma)$ from $(a,b,u)$ to
$(a,b',R\gamma\circ u)$.

(3) The category $\mathcal B$ has an object $b$, and $L\downarrow Rb$ has an object, so $\mathcal A$ has an object. For objects $a$ and $a'$ of $\mathcal A$ there are morphisms $La\to Rb$ and $La'\to Rb'$, since $R$ is final. As $\mathcal B$ is filtered, we may assume that $b=b'$. In the filtered category $L\downarrow Rb$ the two objects have
morphisms to a common object, and so have $a$ and $a'$ in $\mathcal A$. For $\alpha,\beta\colon a\to a'$ choose $u\colon La'\to Rb$. Since $R$ is final, there is $\gamma\colon b\to b'$ with $R\gamma\circ u\circ L\alpha=R\gamma\circ u\circ L\beta$. So $\alpha$ and $\beta$ are parallel morphisms of $L\downarrow Rb'$ from $(a,R\gamma\circ u\circ L\alpha)$ to
$(a',R\gamma\circ u)$, and there is a morphism $\delta\colon a'\to a''$ with $\delta\alpha=\delta\beta$.
:::

:::{prf:definition} Finally small category
:label: def-finally-small

A category $\mathcal J$ is *finally small* if there is a final functor $\mathcal S\to\mathcal J$ on a small category $\mathcal S$. It is *initially small* if $\mathcal J^{\mathrm{op}}$ is finally small.
:::

If $K\colon\mathcal S\to\mathcal J$ is final and $F\colon\mathcal J\to\mathcal C$ is any functor, then restriction along $K$ is a bijection from the cones under $F$ to the cones under $FK$ with the same nadir. This is the first step in the proof of {prf:ref}`thm-final-functor-colimits`, which does not use that the
categories are small. So a cocomplete category has colimits of all diagrams indexed by finally small categories, where colimits of large diagrams are defined as for small ones.

:::{prf:proposition} Finally small filtered categories
:label: prop-finally-small-filtered

Let $\mathcal J$ be a locally small filtered category. It is finally small if and only if there is a set $S$ of objects such that every object of $\mathcal J$ has a morphism to an element of $S$. In this case, the full subcategory whose objects are the elements of $S$ is small, filtered, and final in $\mathcal J$.
:::

:::{prf:proof}
Let $K\colon\mathcal S\to\mathcal J$ be final, with $\mathcal S$ small. For every object $j$ the category $j\downarrow K$ is nonempty, so $j$ has a morphism to an object $Ks$, and these objects form a set. Conversely, let $S$ be a set as in the statement. The full subcategory whose
objects are the elements of $S$ is small, because $\mathcal J$ is locally small. By {prf:ref}`cor-final-full-subcategory` it is filtered and final in $\mathcal J$.
:::

:::{prf:theorem} Products of filtered colimits
:label: thm-filtered-colimits-products

Let $(\mathcal J_a)_{a\in A}$ be a family of small filtered categories indexed by a set, and let $F_a\colon\mathcal J_a\to\mathbf{Set}$ be functors. The canonical map

$$
\mathrm{colim}_{(j_a)_a\in\prod_a\mathcal J_a}\ \prod_{a\in A}F_a(j_a)\to\prod_{a\in A}\ \mathrm{colim}_{j\in\mathcal J_a}F_a(j)
$$

is a bijection.
:::

:::{prf:proof}
Let $x=(x_a)_a$ be an element of the right-hand side. For each $a$ choose an object $j_a$ and an element $y_a\in F_a(j_a)$ that represents $x_a$. The element $(y_a)_a$ of $\prod_aF_a(j_a)$ represents an element with image $x$. So the map is surjective.

The category $\prod_a\mathcal J_a$ is filtered by {prf:ref}`prop-filtered-constructions`. So two elements of the left-hand side have representatives $(y_a)_a$ and $(y'_a)_a$ at the same object $(j_a)_a$. Suppose that they have the same image. Then for each $a$ the elements $y_a$ and $y'_a$ represent the same element of
$\mathrm{colim}\,F_a$. By the description of filtered colimits of sets in {prf:ref}`thm-filtered-colimits-finite-limits` there are morphisms $j_a\to k$ and $j_a\to k$, which may be made equal by a further morphism, such that $y_a$ and $y_a'$ have the same image in $F_a(k)$. So there is a morphism $\gamma_a\colon j_a\to k_a$ with
$F_a(\gamma_a)(y_a)=F_a(\gamma_a)(y'_a)$. The morphism $(\gamma_a)_a$ shows that the two elements of the left-hand side are equal.
:::

:::{prf:example} Categories that are filtered and categories that are not
:label: ex-filtered-categories

1. The finite subsets of a set $X$ form a directed set, and $X$ is their colimit in the category of sets. In the same way, a module is the filtered colimit of its finitely generated submodules.
1. A monoid $M$, viewed as a category with one object, is filtered if and only if for all $m,n\in M$ there is $p\in M$ with $pm=pn$. So a group is filtered only if it is trivial, while a monoid with an element $0$ such that $0\cdot m=0$ for all $m$ is filtered. The category with two objects and two parallel morphisms besides the identities is connected, but
   not filtered.
1. Filtered colimits of sets do not commute with infinite products. For $n,j\in\mathbb N$ let $F(n,j)=\{0,1,\dots,n\}$, with the inclusions for $n\leq n'$. Then $\mathrm{colim}_n\prod_jF(n,j)$ is the set of the bounded sequences of natural numbers, and $\prod_j\mathrm{colim}_nF(n,j)$ is the set of all sequences. In {prf:ref}`thm-filtered-colimits-products` the
   colimit on the left runs over all sequences $(n_j)_j$ instead, and it gives all sequences.
1. The forgetful functor $U$ from groups to sets satisfies the hypotheses of {prf:ref}`cor-filtered-commutation-algebraic`. Let $(G_j)_j$ be a filtered diagram of groups. Any two elements of $\mathrm{colim}_jU(G_j)$ have representatives $x$ and $y$ in one group $G_j$, and the class of $xy$ does not depend on the choices. This multiplication makes the colimit
   of sets a group, which is the colimit of the diagram of groups. The same argument applies to rings and to modules over a ring, because their operations have finitely many arguments.

:::

% history

Directed sets were the first shapes of filtered colimits, and [](#sec-constructing-limits) describes how categories took their place. In the book of Barr and Wells a filtered diagram is indexed by a graph, and the two conditions are stated for paths of the graph
(Section 1.10.2 of {cite}`BarrWells1985`). The same section proves for abelian groups, as a special case of a statement about models of finitary equational theories, that the underlying sets of a filtered colimit are the filtered colimit of the underlying sets (Theorem 1.10.3 of {cite}`BarrWells1985`), as in
the fourth part of {prf:ref}`ex-filtered-categories`.

The Stacks Project defines filtered categories, called directed there as well, by the second condition of {prf:ref}`prop-filtered-characterisations` (Tag 002V of {cite}`StacksProject`), while Riehl uses cones under finite diagrams (Definition 3.8.7 of {cite}`Riehl2016`). The Stacks Project replaces a filtered category by a directed set
(Tag 0032 of {cite}`StacksProject`), and the proof of {prf:ref}`thm-filtered-directed-set` is a variant of the argument there, in which the finite subdiagrams with a terminal object are ordered in such a way that every element has only finitely many smaller ones. The reduction of a countable directed set to a sequence, which
{prf:ref}`prop-filtered-countable-sequence` extends to categories, is a step in its treatment of Mittag-Leffler systems (Tag 0597 of {cite}`StacksProject`).

The Stacks Project mentions the converse in {prf:ref}`thm-filtered-commutation` as an exercise (Tag 002W of {cite}`StacksProject`). Adámek, Rosický, and Vitale recall that a small category is filtered if its colimits commute with finite limits in the category of sets, and they note that this is proved with
representable functors (Introduction, p. 251 of {cite}`AdamekRosickyVitale2010`). The page gives this argument. They also state {prf:ref}`prop-filtered-connected`, with finite graphs in the place of finite categories.

% formalisation-note

In Mathlib, filtered categories are defined by Reid Barton and Kim Morrison in `Mathlib/CategoryTheory/Filtered/Basic.lean`. The files `Final.lean`, `Small.lean`, and `Connected.lean` in the same directory, by Julia Himmel, contain final functors on filtered categories, small filtered subcategories, and the connectedness of filtered
categories, and `CostructuredArrow.lean`, by Jakob von Raumer, contains the third part of {prf:ref}`thm-filtered-comma-final`. The comma categories are in `Mathlib/CategoryTheory/Comma/Final.lean`, the two implications of {prf:ref}`thm-filtered-commutation` are in `Mathlib/CategoryTheory/Limits/FilteredColimitCommutesFiniteLimit.lean`, by Kim Morrison, and in `Mathlib/CategoryTheory/Filtered/OfColimitCommutesFiniteLimit.lean`, by Julia Himmel,
finally small categories are in `Mathlib/CategoryTheory/Limits/FinallySmall.lean`, and products of filtered colimits are in `Mathlib/CategoryTheory/Limits/FilteredColimitCommutesProduct.lean`. Directed sets are reached through `Mathlib/CategoryTheory/Presentable/Directed.lean`, by Joël Riou. The links do not cover
{prf:ref}`ex-filtered-categories`.
