(sec-decision-problems-for-groups)=
# Decision problems for finitely presented groups

A decision problem for finitely presented groups asks for an algorithm that reads a finite presentation, or several of them, and answers a
question about the groups that they define. An example is the question whether the group with the generators $a$ and $b$ and the relators
$a^2$ and $b^3$ has a surjective homomorphism onto the group of the six permutations of three points. One tries the $36$ pairs of
permutations. Twelve pairs $(g,h)$ satisfy $g^2=1$ and $h^3=1$, and six of them generate the group, so the answer is yes.

Two lists decide many such questions. An algorithm can list the words that represent the identity of a group with a given finite
presentation, and it can list the homomorphisms from this group to finite groups. No algorithm lists the remaining words for every finite
presentation, and so there are questions that no algorithm answers. By the Adian–Rabin theorem, the question whether a finite presentation
defines the trivial group is one of them. If the group is known to be virtually abelian, the situation is different. Then an algorithm finds
a normal free abelian subgroup of finite index, and it describes the group by matrices and vectors of integers, with which one can compute.

This page contains, as its main results, the Reidemeister–Schreier theorem, which gives a presentation of a subgroup and an algorithm for
the case of finite index ({prf:ref}`thm-reidemeister-schreier`); the solution of the epimorphism problem for finite and for abelian targets
({prf:ref}`prop-epimorphism-finite-abelian`); an algorithm that finds a normal free abelian subgroup of finite index and the matrices and
the cocycle that belong to it ({prf:ref}`prop-extension-from-presentation`); the largest quotient of a group in which the kernel of a given
homomorphism to a finite group becomes torsion-free and abelian ({prf:ref}`prop-kernel-lattice`); and the Adian–Rabin theorem, which is
stated without proof ({prf:ref}`thm-adian-rabin`).

It also contains the definition of the problems ({prf:ref}`def-problem-for-presentations`); the enumeration of the consequences of the
relators and of the homomorphisms between finitely presented groups ({prf:ref}`prop-consequences-enumerable`); the computation of the
homomorphisms to a finite group ({prf:ref}`prop-finite-quotients-enumerated`); the solution of the word problem for residually finite groups
({prf:ref}`prop-word-problem-residually-finite`); the computation of the abelianisation ({prf:ref}`lem-abelianisation-from-presentation`)
and a criterion for surjective homomorphisms between finitely generated abelian groups ({prf:ref}`lem-epimorphisms-abelian-groups`), with an
example ({prf:ref}`ex-quotients-of-a-free-product`); Schreier transversals and the rewriting of words ({prf:ref}`def-schreier-transversal`
and {prf:ref}`lem-schreier-rewriting`); examples of computations ({prf:ref}`ex-reidemeister-schreier` and {prf:ref}`ex-kernel-lattices`);
Markov properties ({prf:ref}`def-markov-property`); undecidable problems that follow from the Adian–Rabin theorem
({prf:ref}`cor-undecidable-epimorphism-problem` and {prf:ref}`cor-no-bound-virtually-abelian`); and a remark on the epimorphism problem for
nilpotent groups ({prf:ref}`rem-epimorphism-problem-nilpotent`).

**Conventions.** Groups are written multiplicatively with identity $1$. For a set $S$ let $F(S)$ be the free group with the basis $S$. Words
are those of {prf:ref}`def-generating-set`, and the empty word is written $1$. For a subset $R$ of a group let $\langle\langle
R\rangle\rangle$ be its normal closure. The commutator subgroup of $G$ is $G'$, and $G_{\mathrm{ab}}=G/G'$ is the *abelianisation* of $G$.
If $w$ is a word in $x_1,\dots,x_n$ and $g_1,\dots,g_n$ are elements of a group, then $w(g_1,\dots,g_n)$ is the element that arises when
every $x_i$ is replaced by $g_i$. The word $w(v_1,\dots,v_n)$ for words $v_1,\dots,v_n$ is defined in the same way. For an integer $d\ge0$
the group $\mathbb{Z}/d\mathbb{Z}$ is infinite cyclic if $d=0$ and has order $d$ if $d\ge1$. The integer $c$ divides the integer $d$, in
symbols $c\mid d$, if $d\in c\mathbb{Z}$. So every integer divides $0$, and $0$ divides only $0$.

An algorithm is a partial recursive function ({prf:ref}`def-partial-recursive`) between encoded sets. It halts on an input if the function
is defined there. A set is computable if an algorithm that halts on all inputs decides membership in it, and it is enumerable if there is an
algorithm that halts exactly on its elements ({prf:ref}`def-computable-set` and {prf:ref}`def-enumerable-set`). An algorithm computes
something *under an assumption* on the input if it halts with the correct result on all inputs that satisfy the assumption. On the other
inputs it may fail to halt, or it may give a result without meaning. Several computations, also infinitely many that are given by a list,
are carried out *side by side* if, for $s=1,2,\dots$ in turn, the first $s$ of them are carried out for $s$ steps. So each of them is
carried out to its end if it halts, even if others do not.

(sec-finite-presentations-as-inputs)=
## Finite presentations as inputs

:::{prf:definition} Problems for finite presentations
:label: def-problem-for-presentations

1. Let $n,k\ge0$, let $F_n$ be the free group with the basis $x_1,\dots,x_n$, and let $r_1,\dots,r_k$ be words in $x_1,\dots,x_n$. The
   finite presentation $\mathcal{P}=(n;r_1,\dots,r_k)$ *defines* the group

   $$
   G(\mathcal{P})=F_n/\langle\langle r_1,\dots,r_k\rangle\rangle.
   $$

   A *word in the generators of $\mathcal{P}$* is a word in $x_1,\dots,x_n$. It represents an element of $F_n$, and it represents the image
   of this element in $G(\mathcal{P})$.
1. A *multiplication table* is a group structure on a set $\{1,\dots,m\}$ with $m\ge1$ for which the number $1$ is the identity. The
   *presentation of a multiplication table* $Q$ is $\mathcal{T}_Q=(m;\,x_ix_jx_{ij}^{-1}\ (1\le i,j\le m))$, where $ij$ is the product in
   $Q$.
1. The *word problem* for $\mathcal{P}$ is to decide whether a word in the generators of $\mathcal{P}$ represents $1$ in $G(\mathcal{P})$.
   It is *solvable* if the set of the words with this property is computable.
1. Let $\mathcal{X}$ be a property of groups that is *invariant*, that is, a group that is isomorphic to a group with the property
   $\mathcal{X}$ has the property $\mathcal{X}$. The property is *decidable* for finite presentations if the set of the finite presentations
   $\mathcal{P}$ for which $G(\mathcal{P})$ has the property $\mathcal{X}$ is computable, and it is *enumerable* if this set is enumerable.
1. Let $\mathcal{C}$ be a class of groups that is closed under isomorphisms. The *uniform epimorphism problem* for targets in $\mathcal{C}$
   is to decide for two finite presentations $\mathcal{P}_1$ and $\mathcal{P}_2$, under the assumption that $G(\mathcal{P}_2)$ belongs to
   $\mathcal{C}$, whether there is a surjective homomorphism $G(\mathcal{P}_1)\to G(\mathcal{P}_2)$. The problem is *decidable* if there is
   a partial recursive function that is defined at all pairs $(\mathcal{P}_1,\mathcal{P}_2)$ with $G(\mathcal{P}_2)\in\mathcal{C}$ and has
   the value $1$ there if such a homomorphism exists and $0$ if not.
:::

Words are finite sequences of pairs of integers, and finite presentations and multiplication tables are finite sequences of words and of
numbers. With the codings of {prf:ref}`def-standard-codings` they form encoded sets. Every finitely presented group is isomorphic to
$G(\mathcal{P})$ for some $\mathcal{P}$: one numbers the generators and writes the relators as words. Every finite group is isomorphic to a
multiplication table.

If $Q$ is a multiplication table, then $G(\mathcal{T}_Q)$ is isomorphic to $Q$. The relators say that $i\mapsto x_i$ induces a homomorphism
$Q\to G(\mathcal{T}_Q)$, and $x_i\mapsto i$ induces a homomorphism $G(\mathcal{T}_Q)\to Q$. The two homomorphisms are inverse to each other,
because this holds on the generators.

The solvability of the word problem depends only on the group. Let $\theta\colon G(\mathcal{P}')\to G(\mathcal{P})$ be an isomorphism, and
for each of the $m$ generators $x_j$ of $\mathcal{P}'$ let $v_j$ be a word in the generators of $\mathcal{P}$ that represents the image of
$x_j$. A word $w$ in the generators of $\mathcal{P}'$ represents $1$ in $G(\mathcal{P}')$ if and only if the word $w(v_1,\dots,v_m)$
represents $1$ in $G(\mathcal{P})$. So one says that a finitely presented group has a solvable word problem.

:::{prf:proposition} Consequences of the relators
:label: prop-consequences-enumerable

In the following statements $\mathcal{P}$ and $\mathcal{P}'$ stand for finite presentations, and $n$ is the number of the generators of
$\mathcal{P}$.

1. The set of the pairs $(\mathcal{P},w)$ in which $w$ is a word in the generators of $\mathcal{P}$ that represents $1$ in $G(\mathcal{P})$
   is enumerable.
1. Consider the triples that consist of $\mathcal{P}$, $\mathcal{P}'$, and a sequence $(w_1,\dots,w_n)$ of words in the generators of
   $\mathcal{P}'$. The set of those triples is enumerable for which there is a homomorphism $\varphi\colon G(\mathcal{P})\to
   G(\mathcal{P}')$ that maps the element represented by $x_i$ to the element represented by $w_i$, for $1\le i\le n$. The set of the
   triples for which, in addition, $\varphi$ is surjective is enumerable, and so is the set of the triples for which $\varphi$ is an
   isomorphism.
1. The set of the pairs $(\mathcal{P},\mathcal{P}')$ for which there is a surjective homomorphism $G(\mathcal{P})\to G(\mathcal{P}')$ is
   enumerable, and so is the set of the pairs for which $G(\mathcal{P})$ and $G(\mathcal{P}')$ are isomorphic.
1. The properties of being trivial, abelian, and finite are enumerable.
:::

:::{prf:proof}
(1) Let $\mathcal{P}=(n;r_1,\dots,r_k)$. The normal closure of the relators is generated by the elements $ur_iu^{-1}$ with $u\in F_n$. So
$w$ represents $1$ in $G(\mathcal{P})$ if and only if there are a number $l\ge0$, indices $i_1,\dots,i_l$, signs
$\varepsilon_1,\dots,\varepsilon_l$, and words $u_1,\dots,u_l$ such that the words $w$ and

$$
u_1r_{i_1}^{\varepsilon_1}u_1^{-1}\,u_2r_{i_2}^{\varepsilon_2}u_2^{-1}\cdots u_lr_{i_l}^{\varepsilon_l}u_l^{-1}
$$

represent the same element of $F_n$. Two words represent the same element of $F_n$ if and only if they have the same reduced word, and the
reduced word is computed by the deletion of subwords $x_jx_j^{-1}$ and $x_j^{-1}x_j$. So the relation between $(\mathcal{P},w)$ and the
finite sequence of the data $i_j,\varepsilon_j,u_j$ is computable. Its projection is enumerable by {prf:ref}`cor-enumerable-image`.

(2) Let $\mathcal{P}=(n;r_1,\dots,r_k)$, and let $\mathcal{P}'$ have $m$ generators. By {prf:ref}`thm-von-dyck` the homomorphism $\varphi$
exists if and only if the words $r_i(w_1,\dots,w_n)$ with $1\le i\le k$ represent $1$ in $G(\mathcal{P}')$. The algorithm of (1), applied to
these words one after the other, halts on all of them if and only if this holds.

Suppose that $\varphi$ exists. It is surjective if and only if there are words $v_1,\dots,v_m$ in the generators of $\mathcal{P}$ such that
the words $v_j(w_1,\dots,w_n)\,x_j^{-1}$ with $1\le j\le m$ represent $1$ in $G(\mathcal{P}')$. It is an isomorphism if and only if there
are such words for which, in addition, there is a homomorphism $\psi\colon G(\mathcal{P}')\to G(\mathcal{P})$ that maps the element
represented by $x_j$ to the element represented by $v_j$, and the words $w_i(v_1,\dots,v_m)\,x_i^{-1}$ with $1\le i\le n$ represent $1$ in
$G(\mathcal{P})$. The first condition on the words says that $\varphi\circ\psi$ is the identity, and the second one says that
$\psi\circ\varphi$ is the identity. By (1) and the first part of (2) the relations between the triples and the sequences $(v_1,\dots,v_m)$
that occur here are enumerable. So their projections are enumerable by {prf:ref}`cor-enumerable-image`.

(3) These sets are projections of the sets in (2).

(4) The group $G(\mathcal{P})$ is trivial if and only if the words $x_1,\dots,x_n$ represent $1$, and it is abelian if and only if the words
$x_ix_jx_i^{-1}x_j^{-1}$ represent $1$. By (1) there are algorithms that halt exactly in these cases. The group $G(\mathcal{P})$ is finite
if and only if there is a multiplication table $Q$ such that $G(\mathcal{P})$ is isomorphic to $G(\mathcal{T}_Q)$. The multiplication tables
form a computable set, since the group axioms are finitely many conditions on a table. So the property is enumerable by (3) and
{prf:ref}`cor-enumerable-image`.
:::

By {prf:ref}`thm-enumerable-characterisation`, an enumerable set that is not empty is the set of the values of a computable function on
$\mathbb{N}$. So the words that represent $1$ can be listed, and a search through this list ends if the word that is looked for occurs in
it. If it does not occur, the search does not end, and no finite part of the list shows this.

(sec-homomorphisms-to-finite-and-abelian-groups)=
## Homomorphisms to finite and to abelian groups

:::{prf:proposition} Homomorphisms to a finite group
:label: prop-finite-quotients-enumerated

There is an algorithm that computes, from a finite presentation $\mathcal{P}$ with $n$ generators and a multiplication table $Q$, the finite
list of the $n$-tuples $(g_1,\dots,g_n)$ of elements of $Q$ for which there is a homomorphism $G(\mathcal{P})\to Q$ that maps the element
represented by $x_i$ to $g_i$, and the list of those tuples for which the homomorphism is surjective. In particular, the set of the pairs
$(\mathcal{P},Q)$ for which $Q$ is isomorphic to a quotient of $G(\mathcal{P})$ is computable.
:::

:::{prf:proof}
Let $\mathcal{P}=(n;r_1,\dots,r_k)$. By {prf:ref}`thm-von-dyck` the homomorphism exists if and only if $r_i(g_1,\dots,g_n)=1$ for $1\le i\le
k$. This is decided with the multiplication table, and there are $|Q|^n$ tuples. The image is the subgroup that is generated by
$g_1,\dots,g_n$. To compute it, one begins with the set $\{1\}$ and adds products $gg_i$ of elements $g$ of the set that has been obtained
with the generators $g_i$, until no other elements arise. The result is the set of all products of the elements $g_1,\dots,g_n$ with
repetitions. It is a subgroup, because in a finite group the inverse of an element is a power of the element with a positive exponent. The
homomorphism is surjective if and only if this subgroup is $Q$. A group is isomorphic to a quotient of $G(\mathcal{P})$ if and only if there
is a surjective homomorphism from $G(\mathcal{P})$ onto it.
:::

:::{prf:proposition} The word problem for residually finite groups
:label: prop-word-problem-residually-finite

There is an algorithm that decides, for a finite presentation $\mathcal{P}$ and a word $w$ in its generators, under the assumption that
$G(\mathcal{P})$ is residually finite, whether $w$ represents $1$ in $G(\mathcal{P})$. So every finitely presented residually finite group
has a solvable word problem. This holds in particular for all finitely generated virtually abelian groups.
:::

:::{prf:proof}
Two computations are carried out side by side. The first one is the algorithm of {prf:ref}`prop-consequences-enumerable`(1). It halts if and
only if $w$ represents $1$. The second one runs through the list of all multiplication tables $Q$. For each of them it computes the
homomorphisms $G(\mathcal{P})\to Q$ by {prf:ref}`prop-finite-quotients-enumerated`, and it halts as soon as one of them maps the element
represented by $w$ to an element other than $1$. If $w$ represents an element $g\ne1$ and $G(\mathcal{P})$ is residually finite, there is
such a homomorphism. If $w$ represents $1$, there is none. So exactly one of the two computations halts, and this gives the answer. A
finitely generated virtually abelian group is finitely presented and residually finite by {prf:ref}`cor-virtually-abelian-permanence`(1).
:::

:::{prf:lemma} The abelianisation of a finitely presented group
:label: lem-abelianisation-from-presentation

There is an algorithm that computes, from a finite presentation $\mathcal{P}$ with $n$ generators, integers $d_1,\dots,d_n\ge0$ with
$d_1\mid d_2\mid\dots\mid d_n$ and integral matrices $U$ and $U^*$ with $n$ rows and $n$ columns that are inverse to each other, such that
the following holds. For a word $w$ in $x_1,\dots,x_n$ let $e(w)\in\mathbb{Z}^n$ be the column whose $i$-th entry is the sum of the
exponents of $x_i$ in $w$. There is a surjective homomorphism

$$
\theta\colon G(\mathcal{P})\to\bigoplus_{i=1}^n\mathbb{Z}/d_i\mathbb{Z}
$$

that maps the element represented by a word $w$ to the class of $Ue(w)$, and its kernel is the commutator subgroup of $G(\mathcal{P})$.
:::

:::{prf:proof}
If $n=0$, there is nothing to prove. Let $n\ge1$ and $\mathcal{P}=(n;r_1,\dots,r_k)$. We may assume that $k\ge1$, because the empty word can
be added to the relators. The map $w\mapsto e(w)$ induces a surjective homomorphism $e\colon F_n\to\mathbb{Z}^n$. Its kernel is $F_n'$.
Indeed, modulo $F_n'$ the element represented by a word $w$ is equal to $x_1^{e_1}\cdots x_n^{e_n}$, where $(e_1,\dots,e_n)^{\mathsf
T}=e(w)$. Let $N=\langle\langle r_1,\dots,r_k\rangle\rangle$, and let $A$ be the matrix with the columns $e(r_1),\dots,e(r_k)$. Since
$e(ur_i^{\pm1}u^{-1})=\pm e(r_i)$, we have $e(N)=A\mathbb{Z}^k$. The commutator subgroup of $G(\mathcal{P})=F_n/N$ is $F_n'N/N$, and
$F_n'N=e^{-1}(A\mathbb{Z}^k)$. So $e$ induces a surjective homomorphism $G(\mathcal{P})\to\mathbb{Z}^n/A\mathbb{Z}^k$ whose kernel is the
commutator subgroup.

By {prf:ref}`thm-smith-normal-form`(2) there are integral matrices $U$ and $V$ that have integral inverses, such that all entries of $D=UAV$
outside the diagonal are $0$ and the first diagonal entries $d_1,\dots,d_s$ are not $0$ and satisfy $d_1\mid\dots\mid d_s$, while the others
are $0$. We may assume that $d_1,\dots,d_s>0$, since rows of $U$ can be multiplied by $-1$. Let $d_i=0$ for $s<i\le n$. Then
$UA\mathbb{Z}^k=UAV\mathbb{Z}^k=D\mathbb{Z}^k=\bigoplus_id_i\mathbb{Z}$. So multiplication by $U$ induces an isomorphism from
$\mathbb{Z}^n/A\mathbb{Z}^k$ to $\bigoplus_i\mathbb{Z}/d_i\mathbb{Z}$, and $\theta$ is the composition of the two maps.

It remains to compute the matrices. The conditions that $UU^*=U^*U=1$, that $VV^*=V^*V=1$, and that $UAV$ has the form just described are
decided by integer arithmetic. There are quadruples $(U,U^*,V,V^*)$ of integral matrices that satisfy them. So a search through the list of
all quadruples finds the first one ({prf:ref}`prop-computable-set-closure`(5)).
:::

In practice one does not search for $U$ and $V$, but computes them by row and column operations; compare {prf:ref}`thm-kannan-bachem`. Let
$r$ be the number of the indices $i$ with $d_i=0$. They are the last $r$ indices. The lemma shows that $G(\mathcal{P})_{\mathrm{ab}}$ has
the rank $r$, that it is torsion-free if and only if none of the $d_i$ is greater than $1$, and that the last $r$ coordinates of $Ue(w)$ are
the coordinates of the image of the element represented by $w$ in the quotient of $G(\mathcal{P})_{\mathrm{ab}}$ by its torsion subgroup,
which is isomorphic to $\mathbb{Z}^r$.

:::{prf:lemma} Surjective homomorphisms between abelian groups
:label: lem-epimorphisms-abelian-groups

Let $m\ge0$, and let $b_1,\dots,b_m$ and $c_1,\dots,c_m$ be integers $\ge0$ with $b_1\mid b_2\mid\dots\mid b_m$ and $c_1\mid
c_2\mid\dots\mid c_m$. There is a surjective homomorphism

$$
\bigoplus_{i=1}^m\mathbb{Z}/b_i\mathbb{Z}\to\bigoplus_{i=1}^m\mathbb{Z}/c_i\mathbb{Z}
$$

if and only if $c_i\mid b_i$ for $1\le i\le m$.
:::

:::{prf:proof}
If $c_i\mid b_i$ for all $i$, the identity map of $\mathbb{Z}^m$ induces a surjective homomorphism.

Let $B$ and $C$ be the two groups, let $f\colon B\to C$ be a surjective homomorphism, and suppose that $c_i\nmid b_i$ for some $i$. Then
$b_i\ne0$ and $c_i\ne1$. There is a prime power $q=p^e$ with $e\ge1$ such that $q\mid c_i$ and $q\nmid b_i$. If $c_i=0$, one takes $q>b_i$,
and if $c_i\ne0$, one finds $q$ among the prime powers in the factorisation of $c_i$. For an abelian group $E$, written additively, the
quotient $E_q=p^{e-1}E/p^eE$ is a vector space over the field with $p$ elements. For $E=\mathbb{Z}/a\mathbb{Z}$ with $a\ge0$ it has the
dimension $1$ if $q\mid a$, and it is $0$ otherwise. Indeed, if $q\mid a$, then $p^{e-1}E/p^eE$ is isomorphic to
$p^{e-1}\mathbb{Z}/p^e\mathbb{Z}$. If $q\nmid a$, then $a\ne0$, and the greatest common divisor of $a$ and $p^e$ is equal to that of $a$ and
$p^{e-1}$. So $p^eE=p^{e-1}E$. It follows that $\dim B_q$ is the number of the indices $j$ with $q\mid b_j$, and $\dim C_q$ is the number of
the indices $j$ with $q\mid c_j$. If $q\mid b_j$ for some $j\le i$, then $q\mid b_i$, which is false. So $\dim B_q\le m-i$. For all $j\ge i$
we have $q\mid c_i\mid c_j$. So $\dim C_q\ge m-i+1$. But $f$ induces a surjective linear map $B_q\to C_q$, a contradiction.
:::

:::{prf:proposition} Finite and abelian targets
:label: prop-epimorphism-finite-abelian

Let $\mathcal{P}_1$ and $\mathcal{P}_2$ stand for finite presentations.

1. There is an algorithm that computes, from $\mathcal{P}_1$ and $\mathcal{P}_2$, under the assumption that $G(\mathcal{P}_2)$ is finite, a
   multiplication table $Q$, the images of the generators of $\mathcal{P}_2$ under an isomorphism $G(\mathcal{P}_2)\to Q$, and the list of
   all surjective homomorphisms $G(\mathcal{P}_1)\to Q$. In particular, the uniform epimorphism problem for finite targets is decidable.
1. The uniform epimorphism problem for abelian targets is decidable. Let $G(\mathcal{P}_2)$ be abelian, and let $b_1\mid\dots\mid b_m$ and
   $c_1\mid\dots\mid c_m$ be the integers that {prf:ref}`lem-abelianisation-from-presentation` assigns to $\mathcal{P}_1$ and
   $\mathcal{P}_2$, where the shorter one of the two sequences has been extended at its beginning by numbers $1$. There is a surjective
   homomorphism $G(\mathcal{P}_1)\to G(\mathcal{P}_2)$ if and only if $c_i\mid b_i$ for $1\le i\le m$.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-consequences-enumerable`(2) there is an algorithm that halts, for a multiplication table $Q$ and a sequence of words
in the generators of $\mathcal{T}_Q$, if and only if the sequence defines an isomorphism from $G(\mathcal{P}_2)$ to $G(\mathcal{T}_Q)$.
These computations are carried out side by side for all $Q$ and all sequences. If $G(\mathcal{P}_2)$ is finite, one of them halts. The
isomorphism $G(\mathcal{T}_Q)\to Q$, $x_i\mapsto i$, then gives the images of the generators in $Q$. The surjective homomorphisms
$G(\mathcal{P}_1)\to Q$ are computed by {prf:ref}`prop-finite-quotients-enumerated`.

(2) Every homomorphism from $G(\mathcal{P}_1)$ to an abelian group is trivial on the commutator subgroup. So there is a surjective
homomorphism $G(\mathcal{P}_1)\to G(\mathcal{P}_2)$ if and only if there is one from $G(\mathcal{P}_1)_{\mathrm{ab}}$ to
$G(\mathcal{P}_2)=G(\mathcal{P}_2)_{\mathrm{ab}}$. By {prf:ref}`lem-abelianisation-from-presentation` these groups are isomorphic to
$\bigoplus_i\mathbb{Z}/b_i\mathbb{Z}$ and $\bigoplus_i\mathbb{Z}/c_i\mathbb{Z}$, because $\mathbb{Z}/1\mathbb{Z}$ is trivial. The numbers
$1$ at the beginning do not change the divisibility of consecutive terms. So the criterion is that of
{prf:ref}`lem-epimorphisms-abelian-groups`. The numbers are computable, and so the criterion can be decided.
:::

:::{prf:example} Quotients of a free product
:label: ex-quotients-of-a-free-product

Let $G=\langle a,b\mid a^2,b^3\rangle$, and let $S_3$ be the symmetric group of degree $3$. A homomorphism $G\to S_3$ is given by a pair
$(g,h)$ with $g^2=1$ and $h^3=1$. There are four elements $g$ with $g^2=1$ and three elements $h$ with $h^3=1$. So there are $12$
homomorphisms. The pair $(g,h)$ generates $S_3$ if and only if $g$ is a transposition and $h$ has order $3$, and this gives $6$ surjective
homomorphisms. The matrix $A$ in the proof of {prf:ref}`lem-abelianisation-from-presentation` is the diagonal matrix with the entries $2$
and $3$. Its Smith normal form has the diagonal entries $d_1=1$ and $d_2=6$. So $G_{\mathrm{ab}}$ is cyclic of order $6$. By
{prf:ref}`prop-epimorphism-finite-abelian`(2) the abelian quotients of $G$ are the cyclic groups of the orders $1$, $2$, $3$, and $6$.
:::

(sec-reidemeister-schreier)=
## The Reidemeister–Schreier theorem

Schreier's lemma ({prf:ref}`thm-schreier-lemma`) gives generators of a subgroup $H$ of a group with given generators. If the group is given
by a presentation, relators of $H$ are obtained in the same way: the relators of the group are rewritten in the generators of $H$. This
works for every subgroup, and it is an algorithm if the index is finite.

:::{prf:definition} Schreier transversals and rewriting
:label: def-schreier-transversal

Let $S$ be a set and $L$ a subgroup of $F(S)$.

1. A *transversal* of $L$ is a set $T$ of words in $S$ that contains the empty word $1$ and that contains, for every $g\in F(S)$, exactly
   one word that represents an element of the coset $Lg$. This word is denoted by $\overline g$, and $\overline w$ is written for $\overline
   g$ if $w$ is a word that represents $g$. The transversal $T$ is a *Schreier transversal* if every initial segment of a word in $T$
   belongs to $T$.
1. Let $T$ be a transversal of $L$. Let $Y$ be a set of symbols $y_{t,s}$, one for each pair of a word $t\in T$ and an element $s\in S$. For
   $t\in T$ and a word $w=s_1^{\varepsilon_1}\cdots s_l^{\varepsilon_l}$ in $S$ let $t_0=t$ and $t_i=\overline{t_{i-1}s_i^{\varepsilon_i}}$
   for $1\le i\le l$. The *rewritten word* is the word $\tau_t(w)=z_1\cdots z_l$ in $Y$ with

   $$
   z_i=\begin{cases}y_{t_{i-1},s_i}&\text{if }\varepsilon_i=1,\\ y_{t_i,s_i}^{-1}&\text{if }\varepsilon_i=-1.\end{cases}
   $$
1. Let $\sigma\colon F(Y)\to F(S)$ be the homomorphism that maps $y_{t,s}$ to $ts\,(\overline{ts})^{-1}$, for $t\in T$ and $s\in S$.
:::

The words in a Schreier transversal are reduced. If a word $uss^{-1}v$ or $us^{-1}sv$ belonged to $T$, then two different initial segments
of it, namely $u$ and the one that is longer by two letters, would belong to $T$ and represent the same element, which is excluded by item
(1) of the definition. The elements $\sigma(y_{t,s})$ are the generators of $L$ in {prf:ref}`thm-schreier-lemma`, for the basis $S$ of
$F(S)$ and the elements represented by the words in $T$.

:::{prf:lemma} Rewriting
:label: lem-schreier-rewriting

Let $S$ be a set and $L$ a subgroup of $F(S)$.

1. There is a Schreier transversal of $L$ in which every word has the least possible length among the words that represent elements of its
   coset.
1. Let $T$ be a transversal of $L$, and let $t\in T$. For words $v$ and $w$ in $S$ we have $\tau_t(vw)=\tau_t(v)\,\tau_u(w)$ with
   $u=\overline{tv}$. If $v$ and $w$ represent the same element of $F(S)$, then $\tau_t(v)$ and $\tau_t(w)$ represent the same element of
   $F(Y)$.
1. Let $T$ be a transversal of $L$. The image of $\sigma$ is contained in $L$. For every $t\in T$ and every word $w$ in $S$ the element
   $\sigma(\tau_t(w))$ is represented by the word $tw\,(\overline{tw})^{-1}$. In particular, if $w$ represents an element $g$ of $L$, then
   $\sigma(\tau_1(w))=g$.
:::

:::{prf:proof}
(1) The length of a coset is the least length of a word that represents one of its elements. The words are chosen by recursion on the length
of the coset. The coset $L$ is the only one of length $0$, and for it the empty word is chosen. Let $l\ge1$, and suppose that for every
coset of a length less than $l$ a word has been chosen whose length is the length of the coset, such that the initial segments of chosen
words are chosen. Let $C$ be a coset of length $l$. It contains an element that is represented by a word $vs^\varepsilon$ of length $l$ with
$s\in S$ and $\varepsilon\in\{1,-1\}$. The coset $Lv$ has the length $l-1$. If it contained an element represented by a word $v'$ with less
than $l-1$ letters, then $v's^\varepsilon$ would represent an element of $C$. Let $t$ be the word that is chosen for $Lv$. For $C$ one
chooses the word $ts^\varepsilon$, which represents an element of $Lvs^\varepsilon=C$ and has the length $l$. Its proper initial segments
are initial segments of $t$. So the set of the words that are chosen for all cosets is a Schreier transversal.

(2) Let $w=s_1^{\varepsilon_1}\cdots s_l^{\varepsilon_l}$. By induction $t_i=\overline{ts_1^{\varepsilon_1}\cdots s_i^{\varepsilon_i}}$ for
$0\le i\le l$, since $Lt_i=Lt_{i-1}s_i^{\varepsilon_i}$. In particular $t_l=\overline{tw}$. This holds for $v$ in place of $w$ too, and it
gives the first statement. For the second one it suffices that the word $w$ arises from $v$ by the insertion of $s^\varepsilon
s^{-\varepsilon}$ with $s\in S$ and $\varepsilon\in\{1,-1\}$, because two words that represent the same element of $F(S)$ are connected by a
sequence of such insertions and of their inverse operations. By the first statement and since $\overline{ts^\varepsilon s^{-\varepsilon}}=t$
for all $t\in T$, it is enough to show that $\tau_t(s^\varepsilon s^{-\varepsilon})$ represents $1$. If $\varepsilon=1$, then
$t_1=\overline{ts}$ and $t_2=t$, and the word is $y_{t,s}y_{t,s}^{-1}$. If $\varepsilon=-1$, then with $u=\overline{ts^{-1}}$ we have
$t_1=u$ and $t_2=t$, and the word is $y_{u,s}^{-1}y_{u,s}$.

(3) Since $Lts=L\overline{ts}$, the elements $\sigma(y_{t,s})$ belong to $L$. Let $w$ be as in (2). We show that
$\sigma(z_i)=t_{i-1}s_i^{\varepsilon_i}t_i^{-1}$ in $F(S)$. If $\varepsilon_i=1$, this is the definition of $\sigma$. If $\varepsilon_i=-1$,
then $\overline{t_is_i}=t_{i-1}$, because $Lt_is_i=Lt_{i-1}s_i^{-1}s_i$. So $\sigma(z_i)=(t_is_it_{i-1}^{-1})^{-1}=t_{i-1}s_i^{-1}t_i^{-1}$.
The product of these elements for $i=1,\dots,l$ is $t_0s_1^{\varepsilon_1}\cdots s_l^{\varepsilon_l}t_l^{-1}$, which is represented by
$tw\,(\overline{tw})^{-1}$. If $w$ represents an element of $L$ and $t=1$, then $\overline w=1$.
:::

:::{prf:theorem} Reidemeister–Schreier theorem
:label: thm-reidemeister-schreier

Let $G=\langle S\mid R\rangle$ be a group with a presentation, let $\pi\colon F(S)\to G$ be its homomorphism, and let every relator be given
by a word in $S$. Let $H$ be a subgroup of $G$, let $L=\pi^{-1}(H)$, and let $T$ be a transversal of $L$. Let $Y$, $\tau_t$, and $\sigma$ be
as in {prf:ref}`def-schreier-transversal`.

1. The group $H$ has the presentation

   $$
   H=\bigl\langle Y\bigm|\tau_1(t)\ (t\in T),\ \tau_t(r)\ (t\in T,\ r\in R)\bigr\rangle
   $$

   with the homomorphism $\pi\circ\sigma\colon F(Y)\to H$. If a word $w$ in $S$ represents an element $h$ of $H$, then the word $\tau_1(w)$
   in $Y$ represents $h$ with respect to this presentation.
1. Let $T$ be a Schreier transversal. Then the relators $\tau_1(t)$ in (1) can be replaced by those generators $y_{t,s}$ for which the words
   $ts$ and $\overline{ts}$ represent the same element of $F(S)$.
1. Let $T$ be a Schreier transversal, let $S$ be a finite set with $m$ elements and $R$ a finite set with $k$ elements, and let $H$ have the
   finite index $N$ in $G$. Then exactly $N-1$ of the $Nm$ generators $y_{t,s}$ satisfy the condition in (2). If they are deleted, a
   presentation of $H$ with $N(m-1)+1$ generators and $Nk$ relators remains, where the relators are counted with repetitions.
1. There is an algorithm with the following inputs and outputs. The input is a finite presentation $\mathcal{P}$ with $n$ generators,
   together with permutations $g_1,\dots,g_n$ of a set $X=\{1,\dots,N\}$ with $N\ge1$ such that there is a transitive action of
   $G=G(\mathcal{P})$ on $X$ in which the element represented by $x_i$ acts as $g_i$. Let $H=G_1$ be the stabiliser of the point $1$, which
   has the index $N$ in $G$, and let $S=\{x_1,\dots,x_n\}$. The output is a Schreier transversal $T$ of $L=\pi^{-1}(H)$, the presentations
   of $H$ in (1) and (2), and for every generator $y_{t,s}$ a word in the generators of $\mathcal{P}$ that represents the same element of
   $H$. If a word $w$ in the generators of $\mathcal{P}$ is added to the input, the algorithm decides whether $w$ represents an element of
   $H$, and in this case it computes $\tau_1(w)$.
1. Let $\varphi$ be a surjective homomorphism from $G(\mathcal{P})$ onto a multiplication table $Q$. Then the algorithm of (4) can be
   applied to the kernel of $\varphi$ and to the action of $G(\mathcal{P})$ on $Q$ in which $g$ maps $q$ to $\varphi(g)q$. The transversal
   contains for every $q\in Q$ exactly one word that represents an element $g$ with $\varphi(g)=q$.
:::

:::{prf:proof}
(1) Let $\widetilde H$ be the group with the presentation in the statement. For a word $z$ in $Y$ let $[z]$ be the element of $\widetilde H$
that is represented by $z$.

We first show that $\pi\circ\sigma$ induces a homomorphism $\chi\colon\widetilde H\to H$. By {prf:ref}`lem-schreier-rewriting`(3) the image
of $\pi\circ\sigma$ is contained in $\pi(L)=H$. For $t\in T$ we have $\overline t=t$. So the lemma gives $\sigma(\tau_1(t))=1$. For $t\in T$
and $r\in R$ the word $trt^{-1}$ represents an element of $\ker\pi$, which is contained in $L$. So $\overline{tr}=t$, and
$\pi(\sigma(\tau_t(r)))$ is the element represented by $trt^{-1}$, which is $1$. Now $\chi$ exists by {prf:ref}`thm-von-dyck`.

Next we define an action of $F(S)$ from the right on the set $\widetilde H\times T$. For $s\in S$ let

$$
(p,t)\cdot s=\bigl(p\,[y_{t,s}],\,\overline{ts}\bigr).
$$

This is a bijective map from $\widetilde H\times T$ to itself, and its inverse is $(p,t)\mapsto(p\,[y_{u,s}]^{-1},u)$ with
$u=\overline{ts^{-1}}$, because $\overline{us}=t$ for this $u$, and $\overline{\overline{ts}\,s^{-1}}=t$. So the action is defined. We claim
that

$$
(p,t)\cdot w=\bigl(p\,[\tau_t(w)],\,\overline{tw}\bigr)
$$ (eq-rewriting-action)

for all words $w$ in $S$. If $w$ is a single letter $s$ or $s^{-1}$, this follows from the two formulas above, since $\tau_t(s)=y_{t,s}$ and
$\tau_t(s^{-1})=y_{u,s}^{-1}$ with $u=\overline{ts^{-1}}$. The general case follows by induction on the length from the first statement of
{prf:ref}`lem-schreier-rewriting`(2). For $r\in R$ we have $[\tau_t(r)]=1$ and $\overline{tr}=t$. So the relators act trivially. The
elements that act trivially form a normal subgroup of $F(S)$, which therefore contains $\ker\pi=\langle\langle R\rangle\rangle$.

Let $v$ and $w$ be words that represent elements of $L$ with the same image in $H$. Then $(1,1)\cdot v=(1,1)\cdot w$, and by
{eq}`eq-rewriting-action` $[\tau_1(v)]=[\tau_1(w)]$. So there is a map $\rho\colon H\to\widetilde H$ with $\rho(h)=[\tau_1(w)]$ for every
word $w$ in $S$ that represents $h$. It is a homomorphism, since $\tau_1(vw)=\tau_1(v)\tau_1(w)$ if $v$ represents an element of $L$. By
{prf:ref}`lem-schreier-rewriting`(3) we have $\chi(\rho(h))=h$ for all $h\in H$. We show that $\rho(\chi([y_{t,s}]))=[y_{t,s}]$. Let
$u=\overline{ts}$. The element $\chi([y_{t,s}])$ is represented by the word $tsu^{-1}$. By {prf:ref}`lem-schreier-rewriting`(2)

$$
[\tau_1(tsu^{-1})]=[\tau_1(t)]\,[y_{t,s}]\,[\tau_u(u^{-1})],\qquad 1=[\tau_1(uu^{-1})]=[\tau_1(u)]\,[\tau_u(u^{-1})].
$$

Since $\tau_1(t)$ and $\tau_1(u)$ are relators, we have $[\tau_u(u^{-1})]=1$. It follows that $[\tau_1(tsu^{-1})]=[y_{t,s}]$. So
$\rho\circ\chi$ is the identity, and $\chi$ is an isomorphism. This means that $\pi\circ\sigma\colon F(Y)\to H$ is surjective and that its
kernel is the normal closure of the relators. The last statement of (1) is the equation $\chi(\rho(h))=h$.

(2) Let $E$ be the set of the pairs $(t,s)\in T\times S$ for which the words $ts$ and $\overline{ts}$ represent the same element of $F(S)$.
We show that the elements represented by $\tau_1(t)$ with $t\in T$ and the elements $y_{t,s}$ with $(t,s)\in E$ have the same normal closure
in $F(Y)$. Let $M$ be the first normal closure and $M'$ the second one.

Let $t\in T$. By induction on the length of $t$ we show that $\tau_1(t)$ represents an element of $M'$. For the empty word this is clear.
Otherwise $t=us^\varepsilon$, where $u$ is an initial segment of $t$, $s\in S$, and $\varepsilon\in\{1,-1\}$. We have $u\in T$, so
$\overline u=u$ and $\tau_1(t)=\tau_1(u)\tau_u(s^\varepsilon)$. If $\varepsilon=1$, then $\overline{us}=\overline t=t$. So $(u,s)\in E$, and
$\tau_u(s)=y_{u,s}$ belongs to $M'$. If $\varepsilon=-1$, then $\overline{us^{-1}}=t$ and $\tau_u(s^{-1})=y_{t,s}^{-1}$. The words
$ts=us^{-1}s$ and $u$ represent the same element, and so $\overline{ts}=u$ and $(t,s)\in E$. In both cases the claim follows from the
hypothesis of induction for $u$.

Conversely, let $(t,s)\in E$ and $u=\overline{ts}$. By {prf:ref}`lem-schreier-rewriting`(2) the words $\tau_1(ts)=\tau_1(t)y_{t,s}$ and
$\tau_1(u)$ represent the same element of $F(Y)$. So $y_{t,s}=\tau_1(t)^{-1}\tau_1(u)$ in $F(Y)$, and this element belongs to $M$.

(3) The right cosets of $L$ in $F(S)$ correspond to the right cosets of $H$ in $G$. So $T$ has $N$ elements. We assign a pair to every word
$t\in T$ other than $1$. Let $t=us^\varepsilon$ as in (2). The pair is $(u,s)$ if $\varepsilon=1$ and $(t,s)$ if $\varepsilon=-1$. By the
proof of (2) it belongs to $E$. Conversely, let $(t,s)\in E$ and $u=\overline{ts}$. The words $t$ and $u$ are reduced, and $u$ represents
the same element as $ts$. If $t$ ends in the letter $s^{-1}$, then $u$ is the word $t$ without its last letter, and $(t,s)$ is assigned to
$t$. If $t$ does not end in $s^{-1}$, then the word $ts$ is reduced. So $u$ is the word $ts$, and $(t,s)$ is assigned to $u$. In the first
case $(t,s)$ is not assigned to any other word, because the word $ts$, which is not reduced, is not in $T$. In the second case it is not
assigned to any other word either, because $t$ does not end in $s^{-1}$. Hence $|E|=|T|-1=N-1$. The generators $y_{t,s}$ with $(t,s)\in E$
represent $1$. So they can be deleted from the list of generators and from the words $\tau_t(r)$. There remain $Nm-(N-1)=N(m-1)+1$
generators and the $Nk$ words that arise from the words $\tau_t(r)$.

(4) The map $Hg\mapsto g^{-1}\cdot1$ from the set of the right cosets of $H$ in $G$ to $X$ is well defined and injective, because $Hg=Hg'$
if and only if $g'g^{-1}\in H$, and this means that $g^{-1}\cdot1=g'^{-1}\cdot1$. It is surjective, because the action is transitive. So $H$
has the index $N$. For a word $w$ in $x_1,\dots,x_n$ the point $w^{-1}\cdot1$ is computed with the permutations and their inverses. We call
it the point of $w$. Two words represent elements of the same right coset of $L$ if and only if they have the same point, and $w$ represents
an element of $H$ if and only if its point is $1$. The point of $wx_i^\varepsilon$ is the image of the point of $w$ under
$g_i^{-\varepsilon}$. A Schreier transversal is computed as follows. One begins with $T=\{1\}$. If there are $t\in T$, $i\in\{1,\dots,n\}$,
and $\varepsilon\in\{1,-1\}$ such that the point of $tx_i^\varepsilon$ is not the point of a word in $T$, then one adds one such word to
$T$, namely the first one that a fixed method of search finds. If there are no such data, then the set of the points of the words in $T$ is
mapped to itself by all permutations $g_i$ and $g_i^{-1}$. So it is equal to $X$, and the computation is finished. This happens after $N-1$
steps. By construction initial segments of words in $T$ are in $T$. For a word $w$ the word $\overline w$ is the word in $T$ with the same
point as $w$. So $\tau_t(w)$ is computable. Whether two words represent the same element of the free group is decided by their reduced
words. So the presentations in (1) and (2) are computable. The element $\pi(\sigma(y_{t,s}))$ is represented by the word
$ts\,(\overline{ts})^{-1}$.

(5) The action is transitive because $\varphi$ is surjective, and the stabiliser of $1$ is the kernel of $\varphi$. The element of $Q$ that
is called the point of a word $w$ in (4) is $\varphi(g)^{-1}$, where $g$ is the element represented by $w$. Every element of $Q$ is the
point of exactly one word in $T$.
:::

Every subgroup $H$ of finite index in $G(\mathcal{P})$ arises as in (4), because $G(\mathcal{P})$ acts transitively on the set of the left
cosets of $H$, and $H$ is the stabiliser of the coset $H$ ({prf:ref}`prop-transitive-actions-cosets`). One numbers the cosets such that $H$
has the number $1$. For $R=\varnothing$ the theorem shows again that the subgroups of a free group are free (compare
{prf:ref}`thm-schreier`). By (2) a basis of $L$ is given by the elements $\sigma(y_{t,s})$ for the pairs $(t,s)$ for which $ts$ and
$\overline{ts}$ represent different elements. By (3) a subgroup of index $N$ in a free group of rank $m$ has the rank $N(m-1)+1$. The
theorem also gives another proof that a subgroup of finite index in a finitely presented group is finitely presented (compare
{prf:ref}`prop-finitely-presented-finite-index`).

:::{prf:example} The infinite dihedral group
:label: ex-reidemeister-schreier

Let $G=\langle a,b\mid a^2,b^2\rangle$, which is called the infinite dihedral group, and let $\varphi\colon G\to\{1,z\}$ be the homomorphism
onto a group of order $2$ with $\varphi(a)=\varphi(b)=z$. Let $H$ be its kernel. The set $T=\{1,a\}$ is a Schreier transversal. The
generators $y_{1,a}$, $y_{1,b}$, $y_{a,a}$, and $y_{a,b}$ of $H$ represent the elements $1$, $ba^{-1}$, $a^2$, and $ab$. The first one is
the only generator that satisfies the condition in {prf:ref}`thm-reidemeister-schreier`(2). The rewritten relators are

$$
\begin{aligned}
\tau_1(a^2)&=y_{1,a}y_{a,a},&\tau_a(a^2)&=y_{a,a}y_{1,a},\\
\tau_1(b^2)&=y_{1,b}y_{a,b},&\tau_a(b^2)&=y_{a,b}y_{1,b}.
\end{aligned}
$$

Hence $y_{1,a}=y_{a,a}=1$ and $y_{a,b}=y_{1,b}^{-1}$ in $H$, and there are no other relations. So $H$ is infinite cyclic, and it is
generated by the element $ab$. Part (3) of the theorem gives $2\cdot(2-1)+1=3$ generators and $2\cdot2=4$ relators, in accordance with this
computation.
:::

(sec-extension-data-from-a-presentation)=
## Extension data from a presentation

By {prf:ref}`prop-groups-of-extension-data` every finitely generated virtually abelian group is described by extension data, which consist
of a finite group $Q$, a matrix $\rho(q)\in\operatorname{GL}_r(\mathbb{Z})$ for every $q\in Q$, and a vector $\beta(q,t)\in\mathbb{Z}^r$ for
all $q,t\in Q$. The first proposition finds such data if the group is given by a finite presentation. In this description the group law and
the word problem are matters of integer arithmetic.

:::{prf:proposition} Extension data from a finite presentation
:label: prop-extension-from-presentation

There is an algorithm that halts on a finite presentation $\mathcal{P}$ if and only if the group $H=G(\mathcal{P})$ is virtually abelian. In
particular, the property of being virtually abelian is enumerable. If the algorithm halts, it returns

1. a multiplication table $Q$ and a surjective homomorphism $\psi\colon H\to Q$, given by the images of the generators, whose kernel $A$ is
   a free abelian group of a finite rank $r$;
1. words $a_1,\dots,a_r$ in the generators of $\mathcal{P}$ that represent the elements of a basis of $A$, and for every $q\in Q$ a word
   $s(q)$ that represents an element $h$ of $H$ with $\psi(h)=q$, where $s(1)$ is the empty word;
1. the extension data $(Q,\rho,\beta)$ that {prf:ref}`prop-groups-of-extension-data`(2) assigns to the basis and to the elements in (2),
   where $H/A$ is identified with $Q$ by $\psi$. So the map $(x,q)\mapsto a_1^{x_1}\cdots a_r^{x_r}s(q)$ induces an isomorphism from
   $\mathbb{Z}^r\times_\beta Q$ to $H$;
1. for every word $w$ in the generators of $\mathcal{P}$ that is added to the input, the pair $(x,q)$ that corresponds under this
   isomorphism to the element represented by $w$.
:::

:::{prf:proof}
Let $\mathcal{P}$ be a finite presentation. By {prf:ref}`prop-finite-quotients-enumerated` the pairs $(Q,\psi)$ of a multiplication table
$Q$ and a surjective homomorphism $\psi\colon H\to Q$ can be listed. For every such pair the following computation is carried out, and all
these computations are carried out side by side. By {prf:ref}`thm-reidemeister-schreier`(5) one computes a finite presentation
$\mathcal{P}_\psi$ of the group $A=\ker\psi$ and words in the generators of $\mathcal{P}$ that represent the generators $y_1,\dots,y_l$ of
$A$. Then the algorithm of {prf:ref}`prop-consequences-enumerable`(1) is applied to $\mathcal{P}_\psi$ and to the commutators
$y_iy_jy_i^{-1}y_j^{-1}$ with $1\le i,j\le l$, one after the other. It halts on all of them if and only if $A$ is abelian. If this happens,
one computes the integers $d_1,\dots,d_l$ of {prf:ref}`lem-abelianisation-from-presentation` for $\mathcal{P}_\psi$. Since
$A=A_{\mathrm{ab}}$, the group $A$ is torsion-free if and only if no $d_i$ is greater than $1$. If $A$ is torsion-free, the whole algorithm
halts and uses this pair $(Q,\psi)$ for its output. Otherwise it goes on with the other pairs.

So the algorithm halts if and only if there is a surjective homomorphism from $H$ to a finite group whose kernel is abelian and
torsion-free. The kernel has finite index and is finitely generated, because $\mathcal{P}_\psi$ is finite, and a finitely generated
torsion-free abelian group is free abelian by {prf:ref}`lem-abelianisation-from-presentation`. Hence the algorithm halts if and only if $H$
has a normal subgroup of finite index that is a free abelian group of finite rank. Since $H$ is finitely generated, this holds if and only
if $H$ is virtually abelian, by {prf:ref}`prop-normal-lattice`(1).

Suppose that the algorithm has found $(Q,\psi)$. Let $U$ and $U^*$ be the matrices of {prf:ref}`lem-abelianisation-from-presentation` for
$\mathcal{P}_\psi$. Exactly the last $r$ of the numbers $d_i$ are $0$, and the others are $1$. So the lemma gives an isomorphism
$\theta\colon A\to\mathbb{Z}^r$, which maps the element represented by a word $y$ in $y_1,\dots,y_l$ to the last $r$ entries of $Ue(y)$. Let
$c_1,\dots,c_r$ be the last $r$ columns of $U^*$, and let $a_j$ be the word that arises from $y_1^{c_{1j}}\cdots y_l^{c_{lj}}$ when the
$y_i$ are replaced by the words that represent them. The vector $Uc_j$ is the unit vector with the entry $1$ at the place $l-r+j$. So
$\theta$ maps the element represented by $a_j$ to the $j$-th unit vector of $\mathbb{Z}^r$, and these elements form a basis of $A$. For
$q\in Q$ let $s(q)$ be the word in the transversal of {prf:ref}`thm-reidemeister-schreier`(5) that represents an element $h$ with
$\psi(h)=q$. The word for $q=1$ is empty. For $q,t\in Q$ and $1\le j\le r$ the words

$$
s(q)\,a_j\,s(q)^{-1}\qquad\text{and}\qquad s(q)\,s(t)\,s(qt)^{-1}
$$

represent elements of $A$. With {prf:ref}`thm-reidemeister-schreier`(4) they are rewritten as words in $y_1,\dots,y_l$, and $\theta$ is
applied. The results are the $j$-th column of $\rho(q)$ and the vector $\beta(q,t)$ in {prf:ref}`prop-groups-of-extension-data`(2), and that
proposition gives the isomorphism in (3). Now let $w$ be a word in the generators of $\mathcal{P}$ that represents $h$, and let $q=\psi(h)$,
which is computed in $Q$. The word $ws(q)^{-1}$ represents an element of $A$. If $x$ is the image of this element under $\theta$, which is
computed in the same way, then $h=a_1^{x_1}\cdots a_r^{x_r}s(q)$ in $H$. So $(x,q)$ is the pair in (4).
:::

The next proposition starts from any finitely generated group $G$ and a homomorphism from $G$ onto a finite group. It describes the largest
quotient of $G$ in which the image of the kernel of this homomorphism is abelian and torsion-free. This quotient is virtually abelian.

:::{prf:proposition} The lattice of a homomorphism onto a finite group
:label: prop-kernel-lattice

Let $G$ be a finitely generated group, let $\varphi\colon G\to P$ be a surjective homomorphism onto a finite group, and let $K=\ker\varphi$.
Let $M$ be the quotient of the abelian group $K_{\mathrm{ab}}$ by its torsion subgroup, written additively, let $\kappa\colon K\to M$ be the
canonical homomorphism, and let $N=\ker\kappa$. For every $p\in P$ choose an element $s(p)\in G$ with $\varphi(s(p))=p$, where $s(1)=1$.

1. The group $M$ is a free abelian group of finite rank, $N$ is a normal subgroup of $G$, and $P$ acts on $M$ by
   $p\,\kappa(k)=\kappa(s(p)ks(p)^{-1})$ for $p\in P$ and $k\in K$. This action does not depend on the choice of the elements $s(p)$. The
   function

   $$
   \alpha\colon P\times P\to M,\qquad\alpha(p,p')=\kappa\bigl(s(p)\,s(p')\,s(pp')^{-1}\bigr),
   $$

   is a normalised $2$-cocycle, and

   $$
   \Phi\colon G\to M\times_\alpha P,\qquad\Phi(g)=\bigl(\kappa(g\,s(\varphi(g))^{-1}),\,\varphi(g)\bigr),
   $$

   is a surjective homomorphism with the kernel $N$.
1. Let $H$ be a group, let $\psi\colon G\to H$ be a homomorphism, and suppose that the group $\psi(K)$ is abelian and torsion-free. Then
   there is exactly one homomorphism $\bar\psi\colon M\times_\alpha P\to H$ with $\psi=\bar\psi\circ\Phi$. It has the same image as $\psi$.
1. There is an algorithm that computes the following data from a finite presentation $\mathcal{P}$ with $G=G(\mathcal{P})$, a multiplication
   table $P$, and the images of the generators of $\mathcal{P}$ under a surjective homomorphism $\varphi\colon G\to P$: for every $p\in P$ a
   word that represents an element $s(p)$ with $\varphi(s(p))=p$, where the word for $p=1$ is empty, the rank $m$ of $M$, words
   $c_1,\dots,c_m$ that represent elements of $K$ whose images under $\kappa$ are a basis of $M$, the matrices in
   $\operatorname{GL}_m(\mathbb{Z})$ by which the elements of $P$ act on $M$ with respect to this basis, and the coordinates of the vectors
   $\alpha(p,p')$ for $p,p'\in P$. If a word $w$ in the generators of $\mathcal{P}$ is added to the input, the algorithm also computes
   $\varphi(g)$ and the coordinates of $\kappa(g\,s(\varphi(g))^{-1})$ for the element $g$ represented by $w$, that is, the element
   $\Phi(g)$.
:::

:::{prf:proof}
(1) The subgroup $K$ has finite index in $G$. So it is finitely generated by {prf:ref}`cor-finite-index-generators`, and $K_{\mathrm{ab}}$
is a finitely generated abelian group. By {prf:ref}`cor-torsion-free-and-projective-modules-over-pid`(4) the quotient $M$ by the torsion
subgroup is a free abelian group of finite rank. Let $g\in G$. Conjugation by $g$ is an automorphism of the normal subgroup $K$. It maps
$K'$ to $K'$, and the induced automorphism of $K_{\mathrm{ab}}$ maps the torsion subgroup to itself. So it maps $N$ to $N$, and $N$ is
normal in $G$.

Let $E=G/N$. The homomorphism $\kappa$ induces an isomorphism from $K/N$ to $M$. Let $\iota\colon M\to E$ be the inverse of this
isomorphism, followed by the inclusion of $K/N$ in $E$. With the homomorphism $E\to P$ that is induced by $\varphi$, the group $E$ is an
extension of $P$ by $M$. The action of $P$ on $M$ that belongs to it by {prf:ref}`def-group-extension`(4) is the one in the statement, and
it does not depend on the choice of the elements $s(p)$. The cosets $\bar s(p)=s(p)N$ form a normalised section, and $\bar s(p)\bar
s(p')=\iota(\alpha(p,p'))\bar s(pp')$. So $\alpha$ is a normalised $2$-cocycle and the map $M\times_\alpha P\to E$,
$(x,p)\mapsto\iota(x)\bar s(p)$, is an isomorphism, by {prf:ref}`thm-extensions-second-cohomology`(1). For $g\in G$ let $p=\varphi(g)$ and
$k=gs(p)^{-1}$. Then $k\in K$ and $gN=\iota(\kappa(k))\bar s(p)$. So $\Phi$ is the composition of the projection $G\to E$ and the inverse of
this isomorphism. Hence it is a surjective homomorphism with the kernel $N$.

(2) The restriction of $\psi$ to $K$ is trivial on $K'$, because $\psi(K)$ is abelian. So it induces a homomorphism from $K_{\mathrm{ab}}$
to the torsion-free abelian group $\psi(K)$, which is trivial on the torsion subgroup. It follows that $N\subseteq\ker\psi$. Since $\Phi$ is
surjective with the kernel $N$, there is exactly one map $\bar\psi$ with $\psi=\bar\psi\circ\Phi$, it is a homomorphism, and its image is
that of $\psi$.

(3) {prf:ref}`thm-reidemeister-schreier`(5) gives a finite presentation of $K$ with generators $y_1,\dots,y_l$, words in the generators of
$\mathcal{P}$ that represent these generators, and a word $s(p)$ for every $p\in P$, where $s(1)$ is empty. A word in the generators of
$\mathcal{P}$ that represents an element of $K$ is rewritten as a word in $y_1,\dots,y_l$. {prf:ref}`lem-abelianisation-from-presentation`
gives numbers $d_1,\dots,d_l$ and matrices $U$ and $U^*$ for the presentation of $K$. Let $m$ be the number of the indices $i$ with $d_i=0$.
By the lemma $K_{\mathrm{ab}}$ is isomorphic to $\bigoplus_i\mathbb{Z}/d_i\mathbb{Z}$, and the torsion subgroup corresponds to the sum of
the terms with $d_i\ne0$. So $M$ is isomorphic to $\mathbb{Z}^m$ in such a way that $\kappa$ maps the element represented by a word $y$ in
$y_1,\dots,y_l$ to the last $m$ entries of $Ue(y)$. In particular, the coordinates of $\kappa(k)$ are computable from a word that represents
$k\in K$. Let $c_{ij}$, for $1\le j\le m$, be the entries of the last $m$ columns of $U^*$. The word $y_1^{c_{1j}}\cdots y_l^{c_{lj}}$
represents an element that $\kappa$ maps to the $j$-th unit vector, and $c_j$ arises from it when the $y_i$ are replaced by words in the
generators of $\mathcal{P}$. The columns of the matrix by which $p$ acts are the coordinates of the images under $\kappa$ of the elements
represented by $s(p)c_js(p)^{-1}$. The vectors $\alpha(p,p')$ and the values of $\Phi$ are given by the formulas in (1).
:::

For a homomorphism $\psi$ from $G$ to an extension of a finite group by a free abelian group $A$ of finite rank, one can take for $\varphi$
the homomorphism from $G$ onto its image in the finite quotient. Then $\psi(K)\subseteq A$, and by (2) $\psi$ factors through $\Phi$.
Compare {prf:ref}`prop-index-of-image`(3), where the restriction of $\bar\psi$ to $M$ is used to compute the index of the image of $\psi$.

:::{prf:example} Two lattices
:label: ex-kernel-lattices

Let $P=\{1,z\}$ be a group of order $2$.

1. Let $G=\langle a,b\mid a^2,b^2\rangle$ and $\varphi(a)=\varphi(b)=z$. By {prf:ref}`ex-reidemeister-schreier` the kernel $K$ is infinite
   cyclic with the generator $c=ab$. So $M=K$ and $N=1$. For $s(z)=a$ we have $aca^{-1}=ba^{-1}=ba=c^{-1}$ and $s(z)s(z)=1$. Hence $z$ acts
   on $M=\mathbb{Z}$ by $-1$, the cocycle $\alpha$ is $0$, and $\Phi$ is an isomorphism from $G$ to $\mathbb{Z}\rtimes P$.
1. Let $G$ be the free group with the basis $a,b$, and let $\varphi(a)=z$ and $\varphi(b)=1$. With $T=\{1,a\}$
   {prf:ref}`thm-reidemeister-schreier`(2) shows that $K$ is the free group with the basis $b,\,a^2,\,aba^{-1}$. So $M=\mathbb{Z}^3$, where
   the images of these elements are the unit vectors $e_1,e_2,e_3$, and $N=K'$. For $s(z)=a$ the element $z$ acts on $M$ by $e_1\mapsto
   e_3$, $e_2\mapsto e_2$, and $e_3\mapsto e_1$, because $a(aba^{-1})a^{-1}=a^2\,b\,(a^2)^{-1}$ has the same image in $M$ as $b$. The
   cocycle has the value $\alpha(z,z)=e_2$. The group $G/K'$, which is isomorphic to $\mathbb{Z}^3\times_\alpha P$, is virtually abelian and
   torsion-free. Indeed, the elements $(x,1)$ with $x\ne0$ have infinite order. For $x\in\mathbb{Z}^3$ the element $(x,z)^2=(x+zx+e_2,1)$ is
   not $1$, because the second entry of $x+zx+e_2$ is the odd number $2x_2+1$. So $(x,z)^2$ has infinite order in $\mathbb{Z}^3$, and
   $(x,z)$ has infinite order.
:::

(sec-undecidable-problems-for-groups)=
## Undecidable problems

:::{prf:definition} Markov property
:label: def-markov-property

An invariant property $\mathcal{X}$ of groups ({prf:ref}`def-problem-for-presentations`(4)) is a *Markov property* if there is a finitely
presented group that has the property $\mathcal{X}$, and there is a finitely presented group that is not isomorphic to a subgroup of any
finitely presented group with the property $\mathcal{X}$.
:::

Suppose that $\mathcal{X}$ passes to subgroups, that some finitely presented group has the property $\mathcal{X}$, and that another finitely
presented group does not have it. Then $\mathcal{X}$ is a Markov property, since the second group is not isomorphic to a subgroup of a group
with the property $\mathcal{X}$. So the properties of being trivial, abelian, finite, free, and torsion-free are Markov properties. The next
theorem is stated without proof.

:::{prf:theorem} Adian–Rabin theorem
:label: thm-adian-rabin

Let $\mathcal{X}$ be a Markov property. Then $\mathcal{X}$ is not decidable for finite presentations. So there is no algorithm that decides,
for every finite presentation $\mathcal{P}$, whether $G(\mathcal{P})$ has the property $\mathcal{X}$.
:::

:::{prf:corollary} Undecidable problems
:label: cor-undecidable-epimorphism-problem

1. The properties of being trivial, abelian, and finite are enumerable and not decidable for finite presentations.
1. The set of the pairs $(\mathcal{P}_1,\mathcal{P}_2)$ of finite presentations for which there is a surjective homomorphism
   $G(\mathcal{P}_1)\to G(\mathcal{P}_2)$ is enumerable and not computable. The same holds for the set of the pairs for which the two groups
   are isomorphic. This remains true if $\mathcal{P}_1$ is the presentation of the trivial group without generators and only $\mathcal{P}_2$
   varies.
1. The set of the pairs $(\mathcal{P},w)$ in which $\mathcal{P}$ is a finite presentation and $w$ is a word in its generators that does not
   represent $1$ in $G(\mathcal{P})$ is not enumerable. In particular, no algorithm solves the word problem for all finite presentations.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-consequences-enumerable`(4) the properties are enumerable. They pass to subgroups, and the trivial group has them. A
group of order $2$ is not trivial, the group of the permutations of three points is not abelian, and an infinite cyclic group is not finite.
These groups are finitely presented. So the three properties are Markov properties, and {prf:ref}`thm-adian-rabin` applies.

(2) The sets are enumerable by {prf:ref}`prop-consequences-enumerable`(3). Let $\mathcal{P}_1$ be the presentation without generators and
relators. There is a surjective homomorphism from the trivial group $G(\mathcal{P}_1)$ to $G(\mathcal{P}_2)$ if and only if
$G(\mathcal{P}_2)$ is trivial, and this holds if and only if the two groups are isomorphic. So by (1) the set of the presentations
$\mathcal{P}_2$ with this property is enumerable and not computable. If one of the two sets of pairs were computable, this set would be
computable too, by {prf:ref}`prop-computable-set-closure`(3).

(3) A group $G(\mathcal{P})$ is not trivial if and only if one of the finitely many generators of $\mathcal{P}$ does not represent $1$. If
the set in (3) were enumerable, then the set of the finite presentations of nontrivial groups would be enumerable: one carries out the
computations for all generators side by side, and one halts as soon as one of them halts. The set of the finite presentations of the trivial
group is enumerable by (1). So it would be computable by {prf:ref}`thm-post-complementation`, in contradiction to (1). If the set of the
pairs for which $w$ represents $1$ were computable, then its complement, the set in (3), would be computable and hence enumerable
({prf:ref}`prop-computable-set-closure`(2) and {prf:ref}`prop-enumerable-set-closure`(2)).
:::

There are also single finitely presented groups whose word problem is not solvable. This is the Novikov–Boone theorem, from which the
Adian–Rabin theorem is derived. It is not proved here either.

:::{prf:corollary} Recognition of virtually abelian groups
:label: cor-no-bound-virtually-abelian

Let $\mathcal{V}$ be the set of the finite presentations $\mathcal{P}$ for which $G(\mathcal{P})$ is virtually abelian.

1. The property of being virtually abelian is a Markov property. The set $\mathcal{V}$ is enumerable and not computable, and its complement
   in the set of all finite presentations is not enumerable.
1. Consider an algorithm that halts on a finite presentation $\mathcal{P}$ if and only if $\mathcal{P}\in\mathcal{V}$, for instance that of
   {prf:ref}`prop-extension-from-presentation`. There is no computable function $b$ from the set of all finite presentations to $\mathbb{N}$
   such that the algorithm halts on every $\mathcal{P}\in\mathcal{V}$ within $b(\mathcal{P})$ steps. This means the following. Let
   $e\in\mathbb{N}$ be such that, for all finite presentations $\mathcal{P}$ with the code $\ulcorner\mathcal{P}\urcorner$, the value
   $\varphi_e(\ulcorner\mathcal{P}\urcorner)$ is defined if and only if $\mathcal{P}\in\mathcal{V}$. Then there is no computable function
   $b$ on the set of all finite presentations such that $\varphi_{e,b(\mathcal{P})}(\ulcorner\mathcal{P}\urcorner)$ is defined for all
   $\mathcal{P}\in\mathcal{V}$.
:::

:::{prf:proof}
(1) The trivial group is virtually abelian. The free group of rank $2$ is finitely presented. A finitely presented virtually abelian group
does not contain a free subgroup of rank $2$ by {prf:ref}`cor-virtually-abelian-permanence`(4). So the property is a Markov property. By
{prf:ref}`thm-adian-rabin` $\mathcal{V}$ is not computable, and by {prf:ref}`prop-extension-from-presentation` it is enumerable. If the
complement were enumerable too, then $\mathcal{V}$ would be computable by {prf:ref}`thm-post-complementation`.

(2) Suppose that there is such a function $b$. Let $\mathcal{V}_b$ be the set of the finite presentations $\mathcal{P}$ for which
$\varphi_{e,b(\mathcal{P})}(\ulcorner\mathcal{P}\urcorner)$ is defined. It is computable by
{prf:ref}`thm-stage-evaluation-primitive-recursive` and {prf:ref}`prop-computable-set-closure`(1) and (3). By
{prf:ref}`prop-stage-evaluation-basic`(3) we have $\mathcal{V}_b\subseteq\mathcal{V}$, and by the choice of $b$ we have
$\mathcal{V}\subseteq\mathcal{V}_b$. So $\mathcal{V}$ is computable, in contradiction to (1).
:::

In (2) it is essential that $b$ is defined for all finite presentations. The least $s$ for which
$\varphi_{e,s}(\ulcorner\mathcal{P}\urcorner)$ is defined is a partial recursive function of $\mathcal{P}$ with the domain $\mathcal{V}$.
The same argument applies to every enumerable Markov property, for instance to the properties in
{prf:ref}`cor-undecidable-epimorphism-problem`(1). The corollary concerns algorithms that halt exactly on the presentations of virtually
abelian groups. It says nothing about algorithms for other problems in which it is assumed that the given groups are virtually abelian, and
it does not say how the least index of a normal free abelian subgroup depends on the presentation. The epimorphism problem for virtually
abelian targets is the subject of [](#sec-epimorphisms-virtually-abelian).

:::{prf:remark} Nilpotent targets
:label: rem-epimorphism-problem-nilpotent

Let $c\ge2$. The uniform epimorphism problem for the class of the finitely presented nilpotent groups of nilpotency class at most $c$ is not
decidable, not even if both presentations define groups in this class. This is stated here without proof. It shows that
{prf:ref}`prop-epimorphism-finite-abelian`(2) does not extend from abelian to nilpotent targets.
:::

% history

According to Robinson, the word problem, the conjugacy problem, and the isomorphism problem for finitely presented groups were first
formulated by Dehn in 1911 (p. 55 of {cite}`Robinson1996`). Dehn solved them in 1912 for the standard presentations of the fundamental
groups of closed surfaces {cite:p}`Dehn1912`, (Section II.1, p. 89 of {cite}`LyndonSchupp2001`). The problem of finding generators and
relators of a subgroup had been solved only in single cases, as Schreier writes in 1927, until Reidemeister developed a procedure for normal
subgroups of finite index (p. 162 of {cite}`Schreier1927`). Schreier extended it to all subgroups. He first treated arbitrary
representatives of the cosets, and then he chose representatives for which all initial segments are representatives too (§3, pp. 172–179 of
{cite}`Schreier1927`). This is the form of {prf:ref}`thm-reidemeister-schreier`, and it gave him the theorem that subgroups of free groups
are free. The procedure was carried out by computers later. Havas described in 1974 a program that had been used for subgroups of index up
to several hundred (p. 347 of {cite}`Havas1974`). The proof on this page follows neither Schreier nor the book of Lyndon and Schupp. It lets
the free group act on the pairs of an element of the presented group and a word of the transversal.

In the 1950s Novikov and Boone proved independently of each other that there are finitely presented groups whose word problem is not
solvable (Section IV.7, p. 212 of {cite}`LyndonSchupp2001`). Before this, Markov had proved in 1951 for monoids that no property of the kind
that is now named after him can be recognised from a finite presentation. Adian announced in 1955 and proved in 1957 the analogous theorem
for a smaller class of properties of groups. In the same year he stated {prf:ref}`thm-adian-rabin` in full and sketched its proof (Theorem 1
of {cite}`Adyan1957`), and in 1958 he published most of the details. Independently, Rabin proved the theorem in his thesis of 1957 and
published it in 1958 {cite:p}`Rabin1958`. This history and the origin of the name “Markov property”, which Boone introduced in a review of
Rabin's paper, are described by Nyberg-Brodda in the preface to his English translation of the papers of Adian and Markov, which is a
preprint (pp. 3–7 of {cite}`NybergBrodda2022`). The theorem is stated here in the form of the book of Lyndon and Schupp, which contains a
proof (Theorem IV.4.1, pp. 192–193 of {cite}`LyndonSchupp2001`).

Lyndon and Schupp trace the solution of the word problem for residually finite groups back to an idea of McKinsey from 1943, which V. Dyson
applied to groups in 1964 (Theorem IV.4.6, pp. 195–196 of {cite}`LyndonSchupp2001`). Proofs are also in the books of Robinson (2.2.5, p. 55
of {cite}`Robinson1996`) and of Druţu and Kapovich (Proposition 7.121, p. 250 of {cite}`DrutuKapovich2018`).

Remeslennikov asked in 1979 for an algorithm that decides for two finite presentations whether the second group is a homomorphic image of
the first one, and called this the epimorphism problem. His theorem says that there is no such algorithm for the classes in
{prf:ref}`rem-epimorphism-problem-nilpotent`. The proof is written out for commutative nilpotent rings, where Hilbert's tenth problem is
reduced to the epimorphism problem, and he says that the proof for groups is similar (Theorem, p. 762 of {cite}`Remeslennikov1979`). In
contrast to this, the isomorphism problem for finitely generated nilpotent groups was solved by Grunewald and Segal in 1980 (p. 585 of
{cite}`GrunewaldSegal1980II`). Friedl and Löh took up the epimorphism problem in 2021 and noted that it is undecidable for arbitrary targets
and decidable for finite and for abelian ones (Example 1.2, pp. 61–62 of {cite}`FriedlLoeh2021`). They asked whether it is decidable for
virtually abelian targets (Question 1.3, p. 62 of {cite}`FriedlLoeh2021`) and showed that extension data can be computed from a finite
presentation of a virtually abelian group (Proposition 5.4, pp. 74–76 of {cite}`FriedlLoeh2021`).

The form of this computation in {prf:ref}`prop-extension-from-presentation`, a search that does not use a solution of the word problem and
that halts exactly for virtually abelian groups, is taken from a preprint of Lupini, which treats the question of Friedl and Löh (Sections 2
and 11 of {cite}`LupiniEpimorphism2026`). The lattice with its cocycle in {prf:ref}`prop-kernel-lattice` and the observation that the
halting time of the search has no computable bound ({prf:ref}`cor-no-bound-virtually-abelian`) come from the same preprint (Sections 2 and
11 of {cite}`LupiniEpimorphism2026`). It has not been refereed. The proofs are given here in full.

% formalisation-note

In Lean, the library Tau Ceti contains the theorem of Reidemeister and Schreier. The file
`TauCeti/GroupTheory/Presentation/Schreier/Rewriting.lean` defines the rewriting of words for a family of permutations of any set, and the
file `Presentation.lean` in the same directory proves that the rewritten relators, together with the rewritten representatives, present the
stabiliser of a point of a transitive action. This is {prf:ref}`thm-reidemeister-schreier`(1), and the proof has the same idea as the one
given here. The file `TauCeti/GroupTheory/Presentation/Subgroup.lean` gives a presentation of a subgroup from a free basis of its inverse
image in the free group. Mathlib defines finitely presented groups in `Mathlib/GroupTheory/FinitelyPresentedGroup.lean` and residually
finite groups in `Mathlib/GroupTheory/ResiduallyFinite.lean`. The linked declarations do not cover the algorithms of this page, the numbers
of generators and relators in {prf:ref}`thm-reidemeister-schreier`(3), extension data, Markov properties, and the Adian–Rabin theorem.
