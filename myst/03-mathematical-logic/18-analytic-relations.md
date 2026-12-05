(sec-analytic-relations)=
# Analytic equivalence relations

Orbit equivalence relations of Polish group actions are analytic, and many of
them are not Borel. For analytic equivalence relations Silver's dichotomy
becomes Burgess's trichotomy: countably many, $\aleph_1$ many or perfectly many
classes. Every analytic equivalence relation is the orbit equivalence relation
of a Borel action of a standard Borel group (Shelah), and there is a universal
analytic equivalence relation.

:::{prf:definition} Linear orders and well-orders of $\mathbb{N}$
:label: def-lo-wo

$\mathrm{LO}\subseteq2^{\mathbb{N}\times\mathbb{N}}$ is the set of linear
orders of $\mathbb{N}$, a Borel set, and $\mathrm{WO}\subseteq\mathrm{LO}$ the
set of well-orders of $\mathbb{N}$, which is coanalytic and not analytic
(Section 1.7 of {cite}`Gao2009`). The equivalence relation $E_{\omega_1}$ on
$\mathrm{LO}$ identifies two linear orders if both are not well-orders or if
they are isomorphic. It is an analytic equivalence relation with $\aleph_1$
classes, one of which, $\mathrm{LO}\setminus\mathrm{WO}$, is not Borel, and it
does not have perfectly many classes (Section 9.1 of {cite}`Gao2009`).
:::

:::{prf:theorem} Burgess
:label: thm-burgess-union

Let $E$ be an analytic equivalence relation on a standard Borel space $X$. There
are Borel equivalence relations $E_\alpha$ on $X$, for $\alpha<\omega_1$, such
that $E=\bigcap_{\alpha<\omega_1}E_\alpha$ (Theorem 9.1.2 of {cite}`Gao2009`).
:::

:::{prf:definition} $\omega_1$-smooth relations
:label: def-omega1-smooth

An equivalence relation on a standard Borel space is *$\omega_1$-smooth*
if it has a separating family of $\aleph_1$ Borel sets
(Definition 9.1.3 of {cite}`Gao2009`). An $\omega_1$-smooth equivalence relation on a
Polish space has either at most $\aleph_1$ classes or perfectly many classes
(Theorem 9.1.4 of {cite}`Gao2009`).
:::

:::{prf:theorem} Burgess
:label: thm-burgess-trichotomy

An analytic equivalence relation on a standard Borel space has countably many,
$\aleph_1$ many or perfectly many classes (Theorem 9.1.5 of {cite}`Gao2009`).
:::

:::{prf:remark}
:label: rem-aleph1-classes

When an analytic equivalence relation has $\aleph_1$ classes, Borel reducibility
gives no canonical description of it. Gao compares $E_{\omega_1}$ with the
relation $F_{\omega_1}$ on $2^{\mathbb{N}}$ that identifies $x$ and $y$ when the
least ordinals not computable relative to $x$ and to $y$ coincide: both are
analytic with $\aleph_1$ classes, every class of $F_{\omega_1}$ is Borel, and
neither relation is Borel reducible to the other
(Lemmas 9.2.1 and 9.2.2 of {cite}`Gao2009`).
:::

:::{prf:proposition}
:label: prop-universal-analytic

There is an analytic equivalence relation $E$ such that $F\leq_BE$ for every
analytic equivalence relation $F$; in fact every analytic equivalence relation on
$\mathcal{N}$ is continuously embeddable into $E$
(Proposition 9.2.4 of {cite}`Gao2009`).
:::

:::{prf:proof}
Let $U\subseteq\mathcal{N}\times\mathcal{N}^2$ be an analytic set whose sections
$U_x$ are exactly the analytic subsets of $\mathcal{N}^2$, and let $U^*_x$ be the
symmetric relation $U_x\cup U_x^{-1}$. On $\mathcal{N}\times\mathcal{N}$, which
is homeomorphic to $\mathcal{N}$, let $(x,y)\mathrel{E}(x',y')$ if $x=x'$ and
$y,y'$ are equal or joined by a finite chain of $U^*_x$-related points. Then $E$
is an analytic equivalence relation. If $F$ is an analytic equivalence relation
on $\mathcal{N}$, then $F=U_x$ for some $x$, $U^*_x=F$ is already transitive, and
$y\mapsto(x,y)$ is a continuous embedding of $F$ into $E$
(proof of Proposition 9.2.4 of {cite}`Gao2009`).
:::

:::{prf:definition} Standard Borel groups
:label: def-standard-borel-group

A *standard Borel group* is a group with a standard Borel structure in
which the group operations are Borel; a *Borel action* of a standard Borel
group $G$ on a standard Borel space $X$ is a Borel map $G\times X\to X$ that is
an action, and its orbit equivalence relation $E^X_G$ is analytic. A standard
Borel group is *Polishable* if some Polish group topology generates its
Borel structure; such a topology is unique
(Definitions 9.3.1, 9.3.2 and 9.3.5 of {cite}`Gao2009`). Borel subgroups of Polish
groups are standard Borel groups, but $\ell^\infty$, a Borel subgroup of
$\mathbb{R}^{\mathbb{N}}$, is not Polishable (Lemma 9.3.3 of {cite}`Gao2009`).
:::

:::{prf:theorem} Shelah
:label: thm-shelah-borel-groups

Every analytic equivalence relation on a standard Borel space is the orbit
equivalence relation of a Borel action of a standard Borel group
(Theorem 9.3.6 of {cite}`Gao2009`).
:::
