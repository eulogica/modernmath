(sec-simplicial-homotopy-groups)=
# Homotopy groups of Kan complexes

The $n$-th homotopy group of a Kan complex consists of the $n$-simplices whose boundary is constant, up to homotopy. The product of two such simplices is found by filling a horn: the two simplices are faces of a simplex of dimension $n+1$, and the product is a third face.

For example, let $G$ be a group. The nerve of $G$, regarded as a category with one object, is a Kan complex with one vertex. Its edges are the elements of $G$. Two edges are homotopic only if they are equal, and a $2$-simplex with the edges $a$, $b$, and $c$ exists if and only if $c$ is the product of $a$ and $b$. So the first homotopy group is $G$, up to the order of the factors, and the higher homotopy groups are trivial, because simplices of dimension at least two are determined by their boundary.

This page contains the following statements.

* {prf:ref}`def-simplicial-homotopy-groups` introduces pointed simplices and the sets $\pi_n(K,x)$, and {prf:ref}`prop-pointed-simplex-tuples` is the rule for filling horns with pointed simplices.
* {prf:ref}`prop-homotopic-pointed-simplices` describes homotopies between pointed simplices by a single simplex.
* {prf:ref}`thm-simplicial-homotopy-group-structure` constructs the group structure and shows that it is abelian for $n\geq2$. {prf:ref}`prop-simplicial-homotopy-groups-functorial` treats induced homomorphisms, products, and opposite simplicial sets.
* {prf:ref}`thm-simplicial-homotopy-groups-base-point` treats the change of the base point and deduces that homotopy equivalences induce isomorphisms. {prf:ref}`prop-contractible-homotopy-groups` characterises contractible Kan complexes by their homotopy groups.
* {prf:ref}`prop-simplicial-fundamental-group` compares the first homotopy group with the fundamental groupoid, and {prf:ref}`thm-singular-homotopy-groups` compares the homotopy groups of a topological space with those of its singular simplicial set.

If $x$ is a vertex of a simplicial set, then we write $x$ also for all its degenerate simplices, that is, for the constant simplicial maps $\Delta[n]\to\Delta[0]\to K$ with value $x$.

## Pointed simplices

:::{prf:definition} Pointed simplices and homotopy groups
:label: def-simplicial-homotopy-groups

Let $K$ be a Kan complex, $x$ a vertex of $K$, and $n\geq0$. A *pointed $n$-simplex* at $x$ is a simplex $a\in K_n$ whose restriction to $\partial\Delta[n]$ is constant with value $x$. For $n\geq1$ this means that $d_ja=x$ for all $j$, and for $n=0$ every vertex is pointed. We write $P_n(K,x)$ for the set of these simplices and $\pi_n(K,x)$ for the set of their homotopy classes relative to $\partial\Delta[n]$. The class of $a$ is denoted by $[a]$. For $n\geq1$ the set $\pi_n(K,x)$ is the $n$-th *homotopy group* of $K$ at $x$, with the group structure that is constructed below.

A family $(a_0,\dots,a_{n+1})$ in $P_n(K,x)$ *bounds* if there is $w\in K_{n+1}$ with $d_jw=a_j$ for all $j$. Let $0\leq i<n$ and $a,b,c\in P_n(K,x)$. We say that $c$ is an *$i$-product* of $a$ and $b$ if the family with $b$, $c$, $a$ in the places $i$, $i+1$, $i+2$ and with $x$ in all other places bounds.
:::

For $n=1$ and $i=0$ the condition says that there is a $2$-simplex $w$ with $d_2w=a$, $d_0w=b$, and $d_1w=c$. So the edge $a$ is followed by the edge $b$, as in the concatenation of loops in {prf:ref}`def-homotopy-groups`. The set $\pi_0(K,x)$ does not depend on $x$, and it is the set $\pi_0(K)$ of the connected components.

:::{prf:proposition} Filling horns with pointed simplices
:label: prop-pointed-simplex-tuples

Let $K$ be a Kan complex, $x$ a vertex of $K$, and $n\geq0$.

1. Let $a\in P_n(K,x)$ and $0\leq k\leq n$. The family with $a$ in the places $k$ and $k+1$ and with $x$ in all other places bounds.
1. Let $0\leq k\leq n+1$ and $a_j\in P_n(K,x)$ for $j\in[n+1]\setminus\{k\}$. There is $a_k\in P_n(K,x)$ such that $(a_0,\dots,a_{n+1})$ bounds.
1. Let $n\geq1$, and let $m_{pq}\in P_n(K,x)$ for $0\leq p<q\leq n+2$. Consider the families

   $$
     R_q=(m_{0q},\dots,m_{q-1,q},m_{q,q+1},\dots,m_{q,n+2})\qquad(0\leq q\leq n+2),
   $$

   where $m_{pq}$ stands in the place $p$ of $R_q$ and in the place $q-1$ of $R_p$. If $n+2$ of these $n+3$ families bound, then all of them bound.
1. Let $0\leq i<n$, and let $a_{01},a_{12},a_{23},a_{02},a_{13},a_{03}\in P_n(K,x)$. If three of the following four statements hold, then so does the fourth.

* $a_{02}$ is an $i$-product of $a_{01}$ and $a_{12}$.
* $a_{13}$ is an $i$-product of $a_{12}$ and $a_{23}$.
* $a_{03}$ is an $i$-product of $a_{01}$ and $a_{13}$.
* $a_{03}$ is an $i$-product of $a_{02}$ and $a_{23}$.

:::

:::{prf:proof}
(1) By {prf:ref}`prop-simplicial-identities` we have $d_ks_ka=d_{k+1}s_ka=a$, and every other face of $s_ka$ is a degenerate simplex of a face of $a$, so it is $x$.

(2) If $n\geq1$, then all faces of the $a_j$ are $x$. So by {prf:ref}`thm-boundary-horn-maps` there is a simplicial map $\Lambda_k[n+1]\to K$ with the value $a_j$ at the $j$-th facet, for all $j\neq k$. It has an extension $w\in K_{n+1}$. Let $a_k=d_kw$. If $n\geq1$, then $d_ja_k$ is a face of one of the $a_i$ with $i\neq k$, by the simplicial identities. So it is $x$, and $a_k$ is pointed.

(3) Let $k\in[n+2]$ be such that $R_q$ bounds for all $q\neq k$, and choose $w_q\in K_{n+1}$ with the faces $R_q$ for $q\neq k$. For $p<q$ in $[n+2]\setminus\{k\}$ we have $d_pw_q=m_{pq}=d_{q-1}w_p$. So by {prf:ref}`thm-boundary-horn-maps` there is a simplicial map $\Lambda_k[n+2]\to K$ with the value $w_q$ at the $q$-th facet, and it has an extension $z\in K_{n+2}$. Then $d_pd_kz=d_{k-1}d_pz=d_{k-1}w_p=m_{pk}$ for $p<k$, and $d_pd_kz=d_kd_{p+1}z=d_kw_{p+1}=m_{k,p+1}$ for $k\leq p\leq n+1$. So $R_k$ bounds.

(4) We apply (3) to the family with

$$
\begin{array}{lll}
m_{i,i+1}=a_{23},&m_{i,i+2}=a_{13},&m_{i,i+3}=a_{12},\\
m_{i+1,i+2}=a_{03},&m_{i+1,i+3}=a_{02},&m_{i+2,i+3}=a_{01}
\end{array}
$$

and $m_{pq}=x$ in all other cases. The families $R_{i+3}$, $R_i$, $R_{i+2}$, and $R_{i+1}$ bound if and only if the first, the second, the third, and the fourth of the statements holds. For $q\notin\{i,i+1,i+2,i+3\}$ all members of $R_q$ are $x$, and $R_q$ bounds by (1).
:::

:::{prf:proposition} Homotopic pointed simplices
:label: prop-homotopic-pointed-simplices

Let $K$ be a Kan complex, $x$ a vertex of $K$, $n\geq0$, and $a,b\in P_n(K,x)$. For every $k$ with $0\leq k\leq n$ the following statements are equivalent.

1. $[a]=[b]$ in $\pi_n(K,x)$.
1. The family with $a$ in the place $k$, with $b$ in the place $k+1$, and with $x$ in all other places bounds.

:::

:::{prf:proof}
We write $a\sim_k b$ if (2) holds for $k$. By {prf:ref}`prop-pointed-simplex-tuples`(1) the relation $\sim_k$ is reflexive.

We show first that all $\sim_k$ are the same equivalence relation. If $n=0$, then only $k=0$ occurs, and $a\sim_0 b$ means that there is an edge from $b$ to $a$. This is an equivalence relation by {prf:ref}`prop-homotopy-function-complex`(2). Let $n\geq1$ and $0\leq i<n$. We have $a\sim_i b$ if and only if $b$ is an $i$-product of $x$ and $a$, and $b\sim_{i+1} a$ if and only if $b$ is an $i$-product of $a$ and $x$. We use {prf:ref}`prop-pointed-simplex-tuples`(4) three times.

* Let $a\sim_i b$ and $a\sim_i c$. For $a_{01}=a_{12}=a_{02}=x$, $a_{23}=a$, $a_{13}=b$, and $a_{03}=c$ the first, the second, and the fourth statement hold. So $c$ is an $i$-product of $x$ and $b$, that is, $b\sim_i c$. Since $\sim_i$ is reflexive, it is an equivalence relation.
* Let $b\sim_{i+1} a$ and $c\sim_{i+1} a$. For $a_{12}=a_{23}=a_{13}=x$, $a_{01}=a$, $a_{02}=b$, and $a_{03}=c$ the first three statements hold. So $c$ is an $i$-product of $b$ and $x$, that is, $c\sim_{i+1} b$. So $\sim_{i+1}$ is an equivalence relation as well.
* Let $a\sim_i b$. For $a_{01}=x$, $a_{12}=a$, $a_{23}=x$, $a_{02}=b$, $a_{13}=a$, and $a_{03}=a$ the first three statements hold. So $a$ is an $i$-product of $b$ and $x$, that is, $a\sim_{i+1} b$. Conversely let $a\sim_{i+1} b$. Then $b\sim_{i+1} a$, so $b$ is an $i$-product of $a$ and $x$. For $a_{01}=x$, $a_{12}=a$, $a_{23}=x$, $a_{02}=a$, $a_{13}=b$, and $a_{03}=a$ the first, the second, and the fourth statement hold. So $a$ is an $i$-product of $x$ and $b$, that is, $b\sim_i a$, and hence $a\sim_i b$.

So the relations $\sim_0,\dots,\sim_n$ are one and the same equivalence relation, which we denote by $\sim$.

By {prf:ref}`prop-homotopy-function-complex`(3) we have $[a]=[b]$ if and only if there is a homotopy from $a$ to $b$ relative to $\partial\Delta[n]$. Let $h$ be such a homotopy. Let $\chi_j$ for $0\leq j\leq n+1$ be the $n$-simplices of $\Delta[1]$ as in {prf:ref}`prop-combinatorial-homotopy-prism`, let $c_j=h(\mathrm{id}_{[n]},\chi_j)$, and let $w_j=h(s_j\mathrm{id}_{[n]},\chi_{j+1})\in K_{n+1}$ for $0\leq j\leq n$. By that proposition the maps $u\mapsto h(s_ju,\chi_{j+1})$ are a combinatorial homotopy. Then $c_0=b$, $c_{n+1}=a$, $d_jw_j=c_j$, and $d_{j+1}w_j=c_{j+1}$. The other faces of $w_j$ are values of the combinatorial homotopy at simplices of $\partial\Delta[n]$. So they are $x$, because $h$ is relative to $\partial\Delta[n]$. For the same reason the $c_j$ are pointed. Hence $c_j\sim c_{j+1}$ for $0\leq j\leq n$, and so $b\sim a$.

Conversely let $a\sim b$. We put $c_0=b$ and $c_j=a$ for $1\leq j\leq n+1$. For $0\leq j\leq n$ there is $w_j\in K_{n+1}$ with $d_jw_j=c_j$ and $d_{j+1}w_j=c_{j+1}$ whose other faces are $x$. By {prf:ref}`thm-prism-filtration` there is a simplicial map $h\colon\Delta[n]\times\Delta[1]\to K$ that sends the $(n+1)$-simplex $h_j$ of the prism in that theorem to $w_j$ for all $j$, because $d_{j+1}w_j=c_{j+1}=d_{j+1}w_{j+1}$ for $0\leq j<n$. If $F$ is the $i$-th facet of $\Delta[n]$, then the simplices of dimension $n$ that generate $F\times\Delta[1]$ are the faces $d_{i+1}h_j$ with $j<i$ and the faces $d_ih_j$ with $j>i$. Their images are $x$. So $h$ is constant with value $x$ on $\partial\Delta[n]\times\Delta[1]$. Since $d_{n+1}h_n=(\mathrm{id}_{[n]},0)$ and $d_0h_0=(\mathrm{id}_{[n]},1)$, the map $h$ is a homotopy from $c_{n+1}=a$ to $c_0=b$.
:::

## The group structure

:::{prf:theorem} Group structure on the homotopy groups
:label: thm-simplicial-homotopy-group-structure

Let $K$ be a Kan complex, $x$ a vertex of $K$, and $n\geq1$.

1. The set $\pi_n(K,x)$ is a group with a product such that $[a][b]=[c]$ if and only if $c$ is an $(n-1)$-product of $a$ and $b$, for $a,b,c\in P_n(K,x)$. The identity element is $[x]$.
1. If $n\geq2$, then $\pi_n(K,x)$ is abelian, and for every $i$ with $0\leq i<n$ we have $[a][b]=[c]$ if and only if $c$ is an $i$-product of $a$ and $b$.
1. If $n\geq2$, then a family $(a_0,\dots,a_{n+1})$ in $P_n(K,x)$ bounds if and only if $\sum_{j=0}^{n+1}(-1)^j[a_j]=0$ in the abelian group $\pi_n(K,x)$.

:::

:::{prf:proof}
Let $0\leq i<n$. We write $T_i(a,b,c)$ if $c$ is an $i$-product of $a$ and $b$. By {prf:ref}`prop-homotopic-pointed-simplices` each of the statements $T_i(x,a,b)$ and $T_i(a,x,b)$ is equivalent to $[a]=[b]$. We refer to {prf:ref}`prop-pointed-simplex-tuples`(4) by the sextuple $(a_{01},a_{12},a_{23},a_{02},a_{13},a_{03})$. Let $T_i(a,b,c)$ hold.

* If $[c]=[c']$, then $T_i(a,b,c')$, by the sextuple $(a,b,x,c,b,c')$. Conversely, if $T_i(a,b,c')$, then $[c]=[c']$ by the same sextuple.
* If $[b]=[b']$, then $T_i(a,b',c)$, by the sextuple $(a,b,x,c,b',c)$.
* If $[a]=[a']$, then $T_i(a',b,c)$, by the sextuple $(a,x,b,a',b,c)$.

So $T_i(a,b,c)$ depends only on the classes of $a$, $b$, and $c$, and $[c]$ is determined by $[a]$ and $[b]$. By {prf:ref}`prop-pointed-simplex-tuples`(2) there is $c$ with $T_i(a,b,c)$ for all $a$ and $b$. So there is an operation $\cdot_i$ on $\pi_n(K,x)$ such that $[a]\cdot_i[b]=[c]$ if and only if $T_i(a,b,c)$. It is associative by {prf:ref}`prop-pointed-simplex-tuples`(4), and $[x]$ is a two-sided identity. For $a\in P_n(K,x)$ there are $b$ and $b'$ with $T_i(a,b,x)$ and $T_i(b',a,x)$, by {prf:ref}`prop-pointed-simplex-tuples`(2). So $[a]$ has a right inverse and a left inverse, and $\pi_n(K,x)$ is a group with the product $\cdot_i$. For $i=n-1$ this is (1).

(2) Let $n\geq2$ and $0\leq i\leq n-2$. In the following applications of {prf:ref}`prop-pointed-simplex-tuples`(3) we have $m_{pq}=x$ unless $p,q\in\{i,\dots,i+4\}$, and we give the ten remaining elements $m_{i+p,i+q}$ for $0\leq p<q\leq4$ in the order

$$
m_{01},m_{02},m_{03},m_{04};\quad m_{12},m_{13},m_{14};\quad m_{23},m_{24};\quad m_{34},
$$

where we omit $i$ in the indices. The families $R_q$ with $q\notin\{i,\dots,i+4\}$ consist of $x$ only, so they bound by {prf:ref}`prop-pointed-simplex-tuples`(1). For the five other families we give the members in the places $i,\dots,i+3$, in the order $q=i,\dots,i+4$. They bound by {prf:ref}`prop-pointed-simplex-tuples`(1) if they have the form $(a,a,x,x)$, $(x,a,a,x)$, or $(x,x,a,a)$.

First let $T_i(a,b,c)$. The elements $x,x,b,b;\ a,c,b;\ a,x;\ x$ give the families

$$
(x,x,b,b),\quad(x,a,c,b),\quad(x,a,a,x),\quad(b,c,a,x),\quad(b,b,x,x).
$$

The fourth family bounds because of $T_i(a,b,c)$. So the second bounds, and this is $T_{i+1}(b,a,c)$. Hence $[b]\cdot_{i+1}[a]=[a]\cdot_i[b]$.

Secondly, the elements $b,b,x,x;\ b,x,x;\ a,a;\ a$ give the families

$$
(b,b,x,x),\quad(b,b,x,x),\quad(b,b,a,a),\quad(x,x,a,a),\quad(x,x,a,a).
$$

So the family with $b,b,a,a$ in the places $i,\dots,i+3$ bounds.

Finally, let again $T_i(a,b,c)$. The elements $x,b,b,x;\ b,c,a;\ a,a;\ x$ give the families

$$
(x,b,b,x),\quad(x,b,c,a),\quad(b,b,a,a),\quad(b,c,a,x),\quad(x,a,a,x).
$$

The third family bounds by the second step, and the fourth because of $T_i(a,b,c)$. So the second bounds, and this is $T_{i+1}(a,b,c)$. Hence $[a]\cdot_{i+1}[b]=[a]\cdot_i[b]$.

So the operations $\cdot_i$ and $\cdot_{i+1}$ are equal, and $[a]\cdot_i[b]=[b]\cdot_{i+1}[a]=[b]\cdot_i[a]$. This proves (2).

(3) We write the group additively. Let $0\leq i<n$ and $e\in P_n(K,x)$, and let $a_i',a_{i+1}'\in P_n(K,x)$ with $[a_i']=[a_i]-[e]$ and $[a_{i+1}']=[a_{i+1}]-[e]$. We put $a_j'=a_j$ for $j\notin\{i,i+1\}$, and we show that $(a_j)$ bounds if and only if $(a_j')$ bounds. Let $q=i+2$. We apply {prf:ref}`prop-pointed-simplex-tuples`(3) with

$$
\begin{aligned}
m_{jq}&=a_j,\quad m_{j,q+1}=a_j'\quad(j<q),\\
m_{q,j+1}&=a_j\quad(j\geq q),\qquad m_{q+1,j+1}=a_j\quad(j>q),
\end{aligned}
$$

$m_{i,i+1}=e$, and $m_{pp'}=x$ for all other pairs $p<p'$. Then $R_q=(a_j)$ and $R_{q+1}=(a_j')$. For $j<i$ the family $R_j$ has $a_j$ in the places $q-1$ and $q$. For $j\in\{i,i+1\}$ it has $e$, $a_j$, $a_j'$ in the places $i$, $i+1$, $i+2$, and it bounds by (2), because $[a_j']+[e]=[a_j]$. For $j>q+1$ the family $R_j$ has $a_{j-1}$ in the places $q$ and $q+1$. All other members of these families are $x$. So all families except $R_q$ and $R_{q+1}$ bound, and the assertion follows.

We apply this for $i=0,1,\dots,n-1$ and choose $e$ as the member of the family in the place $i$ that has been obtained before. So $(a_j)$ bounds if and only if $(x,\dots,x,a,a_{n+1})$ bounds, where $a\in P_n(K,x)$ has the class $[a]=[a_n]-[a_{n-1}]+\dots+(-1)^n[a_0]$. By {prf:ref}`prop-homotopic-pointed-simplices` this is the case if and only if $[a]=[a_{n+1}]$.
:::

:::{prf:proposition} Induced homomorphisms, products, and opposites
:label: prop-simplicial-homotopy-groups-functorial

Let $K$ and $L$ be Kan complexes, $x$ a vertex of $K$, and $n\geq1$.

1. A simplicial map $f\colon K\to L$ gives a homomorphism $f_*\colon\pi_n(K,x)\to\pi_n(L,f(x))$, $[a]\mapsto[f(a)]$. We have $\mathrm{id}_*=\mathrm{id}$ and $(gf)_*=g_*f_*$ for simplicial maps $g\colon L\to M$ of Kan complexes.
1. If $f,g\colon K\to L$ are homotopic relative to the simplicial subset generated by $x$, then $f_*=g_*$ on $\pi_n(K,x)$.
1. Let $(K_i)_{i\in I}$ be a family of Kan complexes with vertices $x_i$. Then $\prod_iK_i$ is a Kan complex, and the projections give an isomorphism $\pi_n(\prod_iK_i,(x_i))\to\prod_i\pi_n(K_i,x_i)$.
1. We have $P_n(K^{\mathrm{op}},x)=P_n(K,x)$, and two pointed $n$-simplices are homotopic in $K^{\mathrm{op}}$ if and only if they are homotopic in $K$. The group $\pi_1(K^{\mathrm{op}},x)$ is the opposite group of $\pi_1(K,x)$, and $\pi_n(K^{\mathrm{op}},x)=\pi_n(K,x)$ for $n\geq2$.

:::

:::{prf:proof}
(1) The map $f_*$ is well defined by {prf:ref}`prop-simplicial-homotopy-composition`(2). If $c$ is an $(n-1)$-product of $a$ and $b$ because of $w\in K_{n+1}$, then $f(c)$ is an $(n-1)$-product of $f(a)$ and $f(b)$ because of $f(w)$.

(2) Let $h$ be a homotopy from $f$ to $g$ relative to this simplicial subset, and let $a\in P_n(K,x)$. By {prf:ref}`prop-simplicial-homotopy-composition`(2) the map $h\circ(a\times\mathrm{id})$ is a homotopy from $f(a)$ to $g(a)$ relative to $\partial\Delta[n]$.

(3) The product is a Kan complex by {prf:ref}`prop-kan-fibration-closure`(2). A simplex of the product is pointed if and only if all its components are pointed, and a family of pointed simplices bounds if and only if its components bound. So by {prf:ref}`prop-homotopic-pointed-simplices` the map is bijective, and it is a homomorphism by (1).

(4) The simplicial set $K^{\mathrm{op}}$ is a Kan complex by {prf:ref}`prop-kan-fibration-closure`(4). The $j$-th face of an $m$-simplex in $K^{\mathrm{op}}$ is its face with the number $m-j$ in $K$, by {prf:ref}`prop-opposite-standard-simplices`(1). So $P_n(K^{\mathrm{op}},x)=P_n(K,x)$, and a family $(a_0,\dots,a_{n+1})$ bounds in $K$ if and only if $(a_{n+1},\dots,a_0)$ bounds in $K^{\mathrm{op}}$. By {prf:ref}`prop-homotopic-pointed-simplices` the homotopy classes are the same. Moreover $c$ is an $i$-product of $a$ and $b$ in $K$ if and only if $c$ is an $(n-1-i)$-product of $b$ and $a$ in $K^{\mathrm{op}}$. So the assertion follows from {prf:ref}`thm-simplicial-homotopy-group-structure`, where $i=0$ is the only case for $n=1$, and the groups are abelian for $n\geq2$.
:::

## Change of the base point

:::{prf:theorem} Change of the base point and homotopy equivalences
:label: thm-simplicial-homotopy-groups-base-point

Let $K$ be a Kan complex and $n\geq1$. Let $e$ be an edge of $K$ from $x$ to $y$, regarded as a simplicial map $e\colon\Delta[1]\to K$. A homotopy $h\colon\Delta[n]\times\Delta[1]\to K$ from $a\in P_n(K,x)$ to $b\in P_n(K,y)$ is a homotopy *along $e$* if $h(u,t)=e(t)$ for all simplices $(u,t)$ of $\partial\Delta[n]\times\Delta[1]$.

1. There is a unique map $e_*\colon\pi_n(K,x)\to\pi_n(K,y)$ such that $e_*[a]=[b]$ if there is a homotopy from $a$ to $b$ along $e$. It is an isomorphism of groups.
1. The rule $x\mapsto\pi_n(K,x)$, $[e]\mapsto e_*$ is a functor from the fundamental groupoid $\Pi K$ to the category of groups.
1. Let $h$ be a homotopy between simplicial maps $f,g\colon K\to L$ of Kan complexes, from $f$ to $g$, and let $h_x=h(s_0x,\mathrm{id}_{[1]})$ for a vertex $x$ of $K$. Then $g_*=(h_x)_*\circ f_*$ on $\pi_n(K,x)$.
1. If a simplicial map $f\colon K\to L$ of Kan complexes is a homotopy equivalence, then $f_*\colon\pi_n(K,x)\to\pi_n(L,f(x))$ is an isomorphism for every vertex $x$ of $K$.

:::

:::{prf:proof}
(1) By {prf:ref}`thm-simplicial-homotopy-extension`, applied to $\partial\Delta[n]\subseteq\Delta[n]$ and the homotopy $(u,t)\mapsto e(t)$, there is for every $a\in P_n(K,x)$ a homotopy along $e$ from $a$ to some $b\in P_n(K,y)$, and for every $b\in P_n(K,y)$ there is a homotopy along $e$ from some $a\in P_n(K,x)$ to $b$.

Let $h$ and $h'$ be homotopies along $e$ from $a$ to $b$ and from $a'$ to $b'$. We show that $[a]=[a']$ if and only if $[b]=[b']$. Let $[a]=[a']$. By {prf:ref}`prop-homotopy-function-complex`(3) there is a homotopy $k$ from $a$ to $a'$ relative to $\partial\Delta[n]$. By {prf:ref}`prop-prism-horn-filtration` and {prf:ref}`thm-anodyne-pushout-product` the inclusion of

$$
\Bigl(\bigl((\partial\Delta[n]\times\Delta[1])\cup(\Delta[n]\times\{0\})\bigr)\times\Delta[1]\Bigr)\cup\bigl(\Delta[n]\times\Delta[1]\times\partial\Delta[1]\bigr)
$$

into $\Delta[n]\times\Delta[1]\times\Delta[1]$ is an anodyne extension. On this simplicial subset there is a simplicial map to $K$ that is given by $e(t)$ at the simplices $(u,t,r)$ with $u$ in $\partial\Delta[n]$, by $k(u,r)$ at $(u,0,r)$, by $h(u,t)$ at $(u,t,0)$, and by $h'(u,t)$ at $(u,t,1)$. It has an extension to $\Delta[n]\times\Delta[1]\times\Delta[1]$, and the restriction of the extension to $\Delta[n]\times\{1\}\times\Delta[1]$ is a homotopy from $b$ to $b'$ relative to $\partial\Delta[n]$. The converse follows in the same way with $1$ in place of $0$. So $e_*$ exists, and it is unique and bijective.

Let $c$ be an $(n-1)$-product of $a$ and $b$ in $P_n(K,x)$ because of $w\in K_{n+1}$, and let $h_a$, $h_b$, and $h_c$ be homotopies along $e$ from $a$, $b$, and $c$ to $a'$, $b'$, and $c'$. There is a simplicial map $\partial\Delta[n+1]\times\Delta[1]\to K$ that is given by $h_b$, $h_c$, and $h_a$ on the products of the facets with the numbers $n-1$, $n$, and $n+1$ with $\Delta[1]$, and by $(u,t)\mapsto e(t)$ on the products of the other facets with $\Delta[1]$. For on the intersection of two of these products all maps are given by $e(t)$, and we can use {prf:ref}`prop-simplicial-union-colimit`. It is a homotopy from the restriction of $w$. By {prf:ref}`thm-simplicial-homotopy-extension`(2) it has an extension to a homotopy from $w$ to some $w'\in K_{n+1}$. The faces of $w'$ show that $c'$ is an $(n-1)$-product of $a'$ and $b'$. So $e_*$ is a homomorphism by {prf:ref}`thm-simplicial-homotopy-group-structure`(1).

(2) Let $G$ be the groupoid whose objects are the vertices of $K$ and whose morphisms from $x$ to $y$ are the isomorphisms of groups $\pi_n(K,x)\to\pi_n(K,y)$. By {prf:ref}`thm-simplicial-fundamental-groupoid-universal`(1) it suffices to show that $(d_1w)_*=(d_0w)_*\circ(d_2w)_*$ for every $w\in K_2$. Let $x$ be the vertex $0$ of $w$. Let $a\in P_n(K,x)$, let $h$ be a homotopy from $a$ to $b$ along $d_2w$, and let $h'$ be a homotopy from $b$ to $c$ along $d_0w$. By {prf:ref}`thm-anodyne-pushout-product` the inclusion of $(\partial\Delta[n]\times\Delta[2])\cup(\Delta[n]\times\Lambda_1[2])$ into $\Delta[n]\times\Delta[2]$ is an anodyne extension. On this simplicial subset we have the simplicial map to $K$ that is given by $(u,t)\mapsto w(t)$ on $\partial\Delta[n]\times\Delta[2]$ and by $h$ and $h'$ on the products of $\Delta[n]$ with the edges from $0$ to $1$ and from $1$ to $2$. We extend it to $\Delta[n]\times\Delta[2]$ and restrict the extension to the product of $\Delta[n]$ with the edge from $0$ to $2$. This is a homotopy from $a$ to $c$ along $d_1w$.

(3) Let $a\in P_n(K,x)$. Then $h\circ(a\times\mathrm{id})$ is a homotopy from $f(a)$ to $g(a)$. At a simplex $(u,t)$ of $\partial\Delta[n]\times\Delta[1]$ its value is $h(x,t)=h_x(t)$. So it is a homotopy along $h_x$.

(4) Let $g\colon L\to K$ be a simplicial map with $[gf]=[\mathrm{id}_K]$ and $[fg]=[\mathrm{id}_L]$. By {prf:ref}`prop-homotopy-function-complex`(3) there are homotopies from $\mathrm{id}_K$ to $gf$ and from $\mathrm{id}_L$ to $fg$. By (3), (1), and {prf:ref}`prop-simplicial-homotopy-groups-functorial`(1) the maps $(gf)_*=g_*f_*$ and $(fg)_*=f_*g_*$ are bijective on the homotopy groups at all vertices. So $g_*\colon\pi_n(L,f(x))\to\pi_n(K,gf(x))$ is surjective because of the first map, and injective because of the second. Hence $g_*$ is bijective, and so is $f_*$ on $\pi_n(K,x)$.
:::

:::{prf:proposition} Contractible Kan complexes and homotopy groups
:label: prop-contractible-homotopy-groups

A Kan complex $K$ is contractible if and only if it is connected and the groups $\pi_n(K,x)$ are trivial for all $n\geq1$ and all vertices $x$ of $K$.
:::

:::{prf:proof}
Let $K$ be contractible. By {prf:ref}`prop-contractible-kan-complexes` all simplicial maps $\partial\Delta[n]\to K$ with $n\geq0$ have extensions to $\Delta[n]$. For $n=0$ and $n=1$ this shows that $K$ is not empty and connected. For $n\geq1$ and $a\in P_n(K,x)$ the family $(a,x,\dots,x)$ is a simplicial map $\partial\Delta[n+1]\to K$ by {prf:ref}`thm-boundary-horn-maps`. So it bounds, and $[a]=[x]$ by {prf:ref}`prop-homotopic-pointed-simplices`.

Conversely let $K$ be connected with trivial homotopy groups. By {prf:ref}`prop-contractible-kan-complexes` we have to show that every simplicial map $v\colon\partial\Delta[n]\to K$ has an extension to $\Delta[n]$. For $n=0$ this holds because $K$ is not empty, and for $n=1$ by {prf:ref}`prop-homotopy-function-complex`(2). Let $n\geq2$. The restriction of $v$ to $\Lambda_n[n]$ has an extension $\overline v\colon\Delta[n]\to K$. Let $x$ be the vertex $n$ of $\overline v$. By {prf:ref}`prop-nerve-preorders` and {prf:ref}`prop-natural-transformation-homotopy`(1) the identity of $\Delta[n]=N[n]$ is homotopic to the constant map with value $n$. So by {prf:ref}`prop-simplicial-homotopy-composition`(2) the map $v|_{\Lambda_n[n]}$ is homotopic to the constant map with value $x$. By {prf:ref}`thm-simplicial-homotopy-extension`(2) there is a homotopy from $v$ to a simplicial map $v'\colon\partial\Delta[n]\to K$ that is constant with value $x$ on $\Lambda_n[n]$. The value $a$ of $v'$ at the $n$-th facet is a pointed $(n-1)$-simplex at $x$, and $[a]=[x]$ because $\pi_{n-1}(K,x)$ is trivial. By {prf:ref}`prop-homotopic-pointed-simplices` the family $(x,\dots,x,a)$ bounds, that is, $v'$ has an extension to $\Delta[n]$. So $v$ has an extension to $\Delta[n]$ by {prf:ref}`thm-simplicial-homotopy-extension`(2).
:::

## Comparison with fundamental groupoids and topological spaces

:::{prf:proposition} First homotopy group and fundamental groupoid
:label: prop-simplicial-fundamental-group

Let $K$ be a Kan complex and $x$ a vertex of $K$. The rule that sends the class of an edge $a\in P_1(K,x)$ to the morphism $[a]\colon x\to x$ of $\Pi K$ is a bijection of $\pi_1(K,x)$ onto the isotropy group of $\Pi K$ at $x$. If $a$, $b$, and $c$ are elements of $P_1(K,x)$, then $[a][b]=[c]$ in $\pi_1(K,x)$ if and only if $[b]\circ[a]=[c]$ in $\Pi K$. So $\pi_1(K,x)$ is the opposite group of the isotropy group, and $[a]\mapsto[a]^{-1}$ is an isomorphism between the two groups.
:::

:::{prf:proof}
By {prf:ref}`thm-kan-fundamental-groupoid`(2) and {prf:ref}`prop-homotopic-edges` the morphisms from $x$ to $x$ are the classes of the edges from $x$ to $x$ up to homotopy relative to $\partial\Delta[1]$, and by {prf:ref}`prop-homotopy-function-complex`(3) these are the elements of $\pi_1(K,x)$. By {prf:ref}`thm-simplicial-homotopy-group-structure`(1) we have $[a][b]=[c]$ in $\pi_1(K,x)$ if and only if there is $w\in K_2$ with $d_2w=a$, $d_0w=b$, and $d_1w=c$. By {prf:ref}`thm-kan-fundamental-groupoid`(3) this means that $[b]\circ[a]=[c]$ in $\Pi K$.
:::

:::{prf:theorem} Homotopy groups of a topological space
:label: thm-singular-homotopy-groups

For all topological spaces $T$, points $y\in T$, and $n\geq1$ there is an isomorphism of groups

$$
\pi_n(\operatorname{Sing}T,y)\cong\pi_n(T,y).
$$

It is natural in $(T,y)$. Moreover $\pi_0(\operatorname{Sing}T)$ is the set $\pi_0(T)$ of the path components of $T$.
:::

:::{prf:proof}
The simplicial set $\operatorname{Sing}T$ is a Kan complex by {prf:ref}`prop-singular-kan`, and the last assertion is contained in {prf:ref}`prop-singular-connected-components`. The elements of $P_n(\operatorname{Sing}T,y)$ are the continuous maps $a\colon\Delta^n\to T$ with value $y$ on the boundary $\partial\Delta^n$, which consists of the points with a coordinate zero.

*Homotopies.* We show that $[a]=[b]$ in $\pi_n(\operatorname{Sing}T,y)$ if and only if $a$ and $b$ are homotopic relative to $\partial\Delta^n$ as continuous maps. If they are, then we apply {prf:ref}`prop-topological-simplicial-homotopies`(3) to $\partial\Delta[n]\subseteq\Delta[n]$, where $|\Delta[n]|\cong\Delta^n$ by a homeomorphism that maps $|\partial\Delta[n]|$ onto $\partial\Delta^n$, by {prf:ref}`prop-realisation-unions-of-faces`. Conversely let $[a]=[b]$. By {prf:ref}`prop-homotopic-pointed-simplices` there is a continuous map $w\colon\Delta^{n+1}\to T$ with $d_nw=a$ and $d_{n+1}w=b$ whose other faces are constant with value $y$. Then

$$
(t,r)\mapsto w\bigl(t_0,\dots,t_{n-1},(1-r)t_n,rt_n\bigr)\qquad(t\in\Delta^n,\ r\in[0,1])
$$

is a homotopy from $b$ to $a$. If $t_j=0$ for some $j<n$, then the value is $y$ because $d_jw$ is constant, and if $t_n=0$, then it is $a(t)=y$. So the homotopy is relative to $\partial\Delta^n$.

*Products.* For $a,b\in P_n(\operatorname{Sing}T,y)$ let $a\odot b\colon\Delta^n\to T$ be the map

$$
(a\odot b)(t)=\begin{cases}a(t_0,\dots,t_{n-2},t_{n-1}-t_n,2t_n)&\text{if }t_{n-1}\geq t_n,\\b(t_0,\dots,t_{n-2},2t_{n-1},t_n-t_{n-1})&\text{if }t_{n-1}\leq t_n.\end{cases}
$$

If $t_{n-1}=t_n$, then both values are $y$. So $a\odot b$ is continuous, and it is an element of $P_n(\operatorname{Sing}T,y)$. We show that $[a][b]=[a\odot b]$. Let $[a][b]=[c]$. By {prf:ref}`thm-simplicial-homotopy-group-structure`(1) the simplex $c$ is an $(n-1)$-product of $a$ and $b$. Let $w\colon\Delta^{n+1}\to T$ be a continuous map with $d_{n-1}w=b$, $d_nw=c$, and $d_{n+1}w=a$ whose other faces are constant with value $y$. With $m(t)=\min(t_{n-1},t_n)$ the map

$$
(t,r)\mapsto w\bigl(t_0,\dots,t_{n-2},\,t_{n-1}-r\,m(t),\,2r\,m(t),\,t_n-r\,m(t)\bigr)
$$

is a homotopy from $c$ to $a\odot b$. If $t_j=0$ for some $j\leq n-2$, then its value is $y$ because $d_jw$ is constant. If $t_{n-1}t_n=0$, then $m(t)=0$, and the value is $c(t)=y$. So the homotopy is relative to $\partial\Delta^n$, and $[c]=[a\odot b]$ by the first part.

*Cubes.* Let $q_0$ be the map from the point $[0,1]^0$ to the point $\Delta^0$. For $n\geq1$ let

$$
q_n(s_1,\dots,s_n)=\bigl(u_0,\dots,u_{n-2},(1-s_1)u_{n-1},s_1u_{n-1}\bigr),
$$

where $u=q_{n-1}(s_2,\dots,s_n)\in\Delta^{n-1}$.
A point $t\in\Delta^n$ determines $u=(t_0,\dots,t_{n-2},t_{n-1}+t_n)$, and it determines $s_1=t_n/(t_{n-1}+t_n)$ if $t_{n-1}+t_n>0$. The point $t$ belongs to $\partial\Delta^n$ if and only if $u\in\partial\Delta^{n-1}$ or $s_1\in\{0,1\}$. So by induction $q_n\colon[0,1]^n\to\Delta^n$ is surjective, $q_n^{-1}(\partial\Delta^n)=\partial[0,1]^n$, and $q_n$ is injective on the interior of the cube. The maps $q_n$ and $q_n\times\mathrm{id}_{[0,1]}$ are continuous surjective maps of compact Hausdorff spaces, and hence quotient maps. Therefore $a\mapsto a\circ q_n$ is a bijection of $P_n(\operatorname{Sing}T,y)$ onto the set of the $n$-dimensional loops at $y$, and two elements of $P_n(\operatorname{Sing}T,y)$ are homotopic relative to $\partial\Delta^n$ if and only if their images are homotopic relative to $\partial[0,1]^n$. If $t=q_n(s)$, then $t_{n-1}=(1-s_1)u_{n-1}$ and $t_n=s_1u_{n-1}$. So $t_{n-1}\geq t_n$ if $s_1\leq\tfrac12$, and then

$$
\begin{aligned}
(t_0,\dots,t_{n-2},t_{n-1}-t_n,2t_n)&=\bigl(u_0,\dots,u_{n-2},(1-2s_1)u_{n-1},2s_1u_{n-1}\bigr)\\
&=q_n(2s_1,s_2,\dots,s_n).
\end{aligned}
$$

Similarly $(t_0,\dots,t_{n-2},2t_{n-1},t_n-t_{n-1})=q_n(2s_1-1,s_2,\dots,s_n)$ if $s_1\geq\tfrac12$. Hence $(a\odot b)\circ q_n=(a\circ q_n)\cdot(b\circ q_n)$, with the product of {prf:ref}`def-homotopy-groups`. So $[a]\mapsto[a\circ q_n]$ is an isomorphism of groups. It is natural because $f\circ(a\circ q_n)=(f\circ a)\circ q_n$ for every continuous map $f$.
:::

% history

Gabriel and Zisman define the homotopy groups of a pointed simplicial set by the morphisms from
iterated suspensions in a homotopy category, and give a second description by simplices with
constant boundary (Sections VI.3.2–VI.3.4 of {cite}`GabrielZisman1967`). Goerss and Jardine use
homotopy classes of simplices with constant boundary. They construct the product by filling a
horn, prove that it is commutative in dimensions at least two, and let the fundamental groupoid
act on the homotopy groups (Sections I.7 and I.8 of {cite}`GoerssJardine2009`). Weibel starts from
the homotopy relation that is given by a single simplex with two nonconstant faces
(Lemma/Definition 8.3.1, p. 263 of {cite}`Weibel1994`). Cisinski defines the homotopy groups by
iterated loop spaces (Section 3.8 of {cite}`Cisinski2019`). Hovey proves that a nonempty Kan
complex with trivial homotopy groups is contractible (Proposition 3.4.7 of {cite}`Hovey1999`). In
the book of Fritsch and Piccinini the comparison with the homotopy groups of topological spaces
and the criterion for homotopy equivalences are exercises (Section 4.5, Exercises 6 and 7 of
{cite}`FritschPiccinini1990`).

Lurie characterises the group structure by the condition that decides when a family of simplices
with constant boundary is the boundary of a simplex, and treats induced homomorphisms, the
homotopy invariance, and the case of singular simplicial sets (Sections 3.2.2 and 3.2.3 of
{cite}`Kerodon`). The criterion for contractible Kan complexes is in Section 3.2.4 of
{cite}`Kerodon`. In the books of Goerss and Jardine and of Lurie the first factor of a product
stands in the place $n-1$ and the second in the place $n+1$. So for $n=1$ their groups are the
opposite groups of the ones on this page, and they agree with the isotropy groups of the
fundamental groupoid (Sections I.7 and I.8 of {cite}`GoerssJardine2009`; Example 3.2.2.12 of
{cite}`Kerodon`).

% formalisation-note

In Mathlib, Joël Riou treats pointed simplices, the homotopy relation that is given by a single simplex, and the multiplication relation in `AlgebraicTopology/SimplicialSet/KanComplex/MulStruct.lean`, with the associativity, the identities, and the existence of products and left inverses in this form. The homotopy groups themselves, their functoriality, and the comparison with topological spaces are not defined there at the commit used here.
