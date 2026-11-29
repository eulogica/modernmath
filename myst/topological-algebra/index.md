(sec-about-ta)=
# Topological algebra

This part of [ModernMath](#sec-modernmath) treats the general theory of
topological groups, not necessarily metrizable, and of topological rings,
fields and modules. Its permanent tags begin with 7.

Its entries form five strands, which the map on the
[front page](#sec-modernmath) shows. *Topological groups* covers
[group topologies and the neighbourhoods of the identity](#sec-topological-groups),
[subgroups, quotients, products, inverse limits and the isomorphism theorems](#sec-subgroups-quotients-products),
[separation](#sec-separation), where a $T_0$ group turns out to be completely
regular, and [the connected component and its relatives](#sec-connectedness).
*Uniformities and completions* introduces the
[left, right, two-sided and Roelcke uniformities](#sec-group-uniformities) and
the [Raikov and Weil completions](#sec-group-completions). *Locally compact
groups* treats [locally compact groups, the open mapping theorem and Haar
measure](#sec-locally-compact-groups),
[van Dantzig's theorem on totally disconnected groups](#sec-van-dantzig),
[profinite groups](#sec-profinite) and
[Pontryagin duality](#sec-pontryagin-duality). *Topological rings and fields*
treats [topological rings and modules and their completions](#sec-topological-rings),
[topological division rings and fields with absolute values](#sec-topological-fields).
*Categories of topological groups* uses the
[quasi-abelian categories and their left hearts](#sec-quasi-abelian-categories),
and the [regular, exact and homological categories and their exact completions](#sec-regular-categories),
of the part Category theory; shows that [the Hausdorff, the locally compact and the Polish abelian groups](#sec-categories-abelian-groups)
form quasi-abelian categories that are not abelian, with many thick
subcategories, Pontryagin duality as an equivalence and the known projective
and injective objects; describes the
[left heart of the category of abelian Polish groups](#sec-left-heart-polish)
as the category of abelian groups with a Polish cover and Borel-definable
homomorphisms; and describes the
[exact completion of the category of all Polish groups](#sec-exact-completion-polish)
in the same way.

The part on [Polish groups](#sec-about-pg) specialises this theory to
separable completely metrizable groups, and the part on
[topological dynamics](#sec-about) uses the right uniformity of
[](#sec-group-uniformities) for its greatest ambits. The last strand
uses the Polish subgroups of the part on Borel complexity
([](#sec-polish-subgroups)); its general categorical background is in
the part [Category theory](#sec-about-ct), in
[](#sec-quasi-abelian-categories) and [](#sec-regular-categories).

**Conventions.** Topological groups are not assumed to be Hausdorff,
as in {cite}`AussenhoferDikranjanGiordanoBruno2022` and {cite}`Bourbaki1989`;
locally compact and compact groups are. The identity of a group $G$ is $e_G$,
or $e$, and $\mathcal{V}(e_G)$ is the filter of its neighbourhoods. The right
uniformity of $G$ has the entourages $\{(x,y):yx^{-1}\in V\}$ and the left
uniformity the entourages $\{(x,y):x^{-1}y\in V\}$, for $V\in\mathcal{V}(e_G)$,
as in Chapter III, §3, no. 1 of {cite}`Bourbaki1989`; the right uniformity is the
one of {prf:ref}`def-ruc`. A group is *complete* when it is
complete in the sense of Raikov, for its two-sided uniformity, and
*Weil complete* when it is complete for its left (equivalently, its right)
uniformity, as in Chapter 7 of {cite}`AussenhoferDikranjanGiordanoBruno2022`;
Bourbaki's complete groups are the Weil complete ones. A space is
*totally disconnected* if its connected components are points, as in
Chapter I, §11, no. 5 of {cite}`Bourbaki1989` and Section 5.1 of {cite}`EnglerPrestel2005`;
Außenhofer, Dikranjan and Giordano Bruno call such spaces hereditarily
disconnected ({prf:ref}`rem-kinds-of-disconnectedness`). Rings are
associative and need not be commutative; topological modules are over
topological rings with an identity. Fields are commutative; a topological
field is a commutative topological division ring. In the categories of
topological groups of the last strand the morphisms are the continuous
homomorphisms, and a Polish subgroup is as in
{prf:ref}`def-cc-polish-subgroup`; the cited papers call these
subgroups Polishable. Exact, left exact and right exact functors between
quasi-abelian categories are as in {prf:ref}`def-exact-functors`, which
follows Section 2.3 of {cite}`Lupini2024Heart`; the part Category theory also
uses *left exact* for functors that preserve finite limits
({prf:ref}`def-preserve-reflect-create`).

**Status of the seed entries.** The seed entries were drafted with the
help of an AI assistant from the full texts of the cited books, papers and
preprint, in the editor's reference library. Every statement and attribution was checked
against the full text of the work cited for it, with the locator given there,
and every bibliographic record against the publisher's record or the
publisher's copy of the edition read. Attributions to authors whose works are
not cited directly are those of the cited works, and say so. The short proofs
follow the cited sources, except for a few short deductions from cited results,
such as the proof of {prf:ref}`prop-compact-discrete-abelian` and the
normalisation step in the proof of {prf:ref}`thm-archimedean-complete-fields`.
[](#sec-exact-completion-polish)
rests on the editor's preprint {cite}`LupiniExactCompletion2026`, read in its
version 1, which has not been refereed; the other sections of the last strand
rest on refereed papers and on the book
{cite}`AussenhoferDikranjanGiordanoBruno2022`. The entries were then reviewed
against the same sources by a second AI assistant, which corrected some proofs,
hypotheses and locators. They have not yet been reviewed by the editor or by
experts.

```{toctree}
:maxdepth: 1
:glob:

[0-9]*
```
