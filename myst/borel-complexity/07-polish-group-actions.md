(sec-actions-bc)=
# Polish group actions

Most equivalence relations that arise in classification problems are orbit
equivalence relations of actions of Polish groups. Such an equivalence relation
is analytic and its classes are Borel. For the descriptive theory it makes no
difference whether the action is continuous or merely Borel.

:::{prf:definition} Polish and Borel $G$-spaces
:label: def-g-space-bc

Let $G$ be a Polish group. A *Polish $G$-space* is a Polish space $X$ with
a continuous action $G\times X\to X$, $(g,x)\mapsto g\cdot x$
(Definition 3.1.2 of {cite}`Gao2009`). A *Borel $G$-space* is a standard Borel
space $X$ with an action $G\times X\to X$ that is a Borel map
(Definition 3.3.1 of {cite}`Gao2009`). An action of a Polish group on a metrizable
space is continuous if and only if it is separately continuous
(Theorem 3.1.4 of {cite}`Gao2009`).
:::

:::{prf:definition} Orbits and orbit equivalence relations
:label: def-orbit-er

Let $X$ be a $G$-space. The *orbit* of $x\in X$ is $G\cdot x$ and its
*stabiliser* is $G_x=\{g\in G : g\cdot x=x\}$. The *orbit equivalence
relation* $E^X_G$ is given by $x\mathrel{E^X_G}y$ if and only if
$g\cdot x=y$ for some $g\in G$ (Definition 3.4.2 of {cite}`Gao2009`).
:::

:::{prf:proposition}
:label: prop-orbit-er-analytic-bc

If $X$ is a Borel $G$-space, then $E^X_G$ is an analytic subset of $X\times X$
(Section 3.4 of {cite}`Gao2009`).
:::

:::{prf:proof}
$E^X_G$ is the projection to $X\times X$ of the Borel set
$\{(x,y,g)\in X\times X\times G : g\cdot x=y\}$, so it is analytic by
{prf:ref}`prop-analytic-projections`.
:::

:::{prf:theorem} Miller
:label: thm-miller-bc

Let $X$ be a Borel $G$-space. For every $x\in X$ the stabiliser $G_x$ is closed
in $G$ and the orbit $G\cdot x$ is Borel (Theorem 3.3.2 of {cite}`Gao2009`; Theorems 9.17 and 15.14 of {cite}`Kechris1995`).
:::

:::{prf:remark}
:label: rem-orbit-er-not-borel

By {prf:ref}`thm-miller-bc`, an analytic equivalence relation with a non-Borel
class is not an orbit equivalence relation of a Borel action of a Polish group
(Section 3.4 of {cite}`Gao2009`). On the other hand, an orbit equivalence relation
need not be Borel, although all its classes are: isomorphism of countable
graphs is an example ({prf:ref}`thm-complete-analytic`).
:::

:::{prf:theorem} Becker–Kechris
:label: thm-becker-kechris-realisation

Every Borel $G$-space is Borel isomorphic to a Polish $G$-space. Equivalently,
if $X$ is a Borel $G$-space, there is a Polish topology on $X$ that generates
its Borel structure and makes the action continuous
(Theorem 5.2.1 of {cite}`BeckerKechris1996`; Theorem 4.4.6 of {cite}`Gao2009`).
:::

:::{prf:theorem} Becker–Kechris
:label: thm-universal-g-space-bc

For every Polish group $G$ there is a *universal* Borel $G$-space $U_G$:
every Borel $G$-space admits a Borel injection into $U_G$ that commutes with
the actions (Theorem 2.6.1 of {cite}`BeckerKechris1996`; Theorem 3.3.4 of {cite}`Gao2009`).
:::

:::{prf:theorem} Effros
:label: thm-effros-bc

Let $X$ be a Polish $G$-space and $x\in X$. The following are equivalent
(Theorem 3.2.4 of {cite}`Gao2009`).

1. The canonical map $gG_x\mapsto g\cdot x$ from $G/G_x$ onto $G\cdot x$ is
   a homeomorphism.
1. $G\cdot x$ is non-meagre in its relative topology.
1. $G\cdot x$ is $G_\delta$ in $X$.

Moreover, $E^X_G$ is $G_\delta$ if and only if every orbit is $G_\delta$, if
and only if the quotient space $X/G$ is $T_0$ (Theorem 3.4.4 of {cite}`Gao2009`).
:::
