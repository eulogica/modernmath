(sec-about-ta)=
# Topological algebra

This part of [ModernMath](#sec-modernmath) treats the general theory of
topological groups, not necessarily metrizable, and of topological rings,
fields and modules. Its permanent tags begin with 7.

Its entries form four strands, which the map on the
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

The part on [Polish groups](#sec-about-pg) specialises this theory to
separable completely metrizable groups, and the part on
[topological dynamics](#sec-about) uses the right uniformity of
[](#sec-group-uniformities) for its greatest ambits.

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
field is a commutative topological division ring.

**Status of the seed entries.** The seed entries were drafted with the
help of an AI assistant from the full texts of the cited books and paper, in
the editor's reference library. Every statement and attribution was checked
against the full text of the work cited for it, with the locator given there,
and every bibliographic record against the publisher's record or the
publisher's copy of the edition read. Attributions to authors whose works are
not cited directly are those of the cited books, and say so. The short proofs
follow the cited sources. The entries have not yet been reviewed by the editor
or by experts.

```{toctree}
:maxdepth: 1
:glob:

[0-9]*
```
