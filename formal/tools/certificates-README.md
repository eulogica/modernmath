# Certificates of ModernMath's Lean proofs

This branch is written only by the workflow `.github/workflows/certify.yml` of
<https://github.com/eulogica/modernmath>, on every change to `main` that touches the Lean
library. Do not edit it by hand.

`certificates/<tag>.json` is the certificate of the statement of ModernMath with that
permanent tag (<https://modernmath.com/latex/tag/<tag>.html>). It records:

* the Lean statements that formalise it (`certified`) and those not yet proved
  (`not_yet_proved`), so `coverage` is `full` or `part`;
* the checks that `lake comparator --paranoid` passed. The comparison checks that each
  Lean theorem of the proof file proves exactly the statement of the statement file,
  that it uses only `propext`, `Quot.sound` and `Classical.choice`, and that Lean's
  kernel and the other bundled checkers accept it;
* the Lean toolchain, the Mathlib commit and the commit of ModernMath it was issued at,
  and the SHA-256 of the files it read;
* `reviewed`: whether a person has read the Lean statements against the entry. Until a
  person has, the certificate shows that the Lean statements are proved, not that they
  say what the entry says.

To check a certificate again without installing anything, fork
<https://github.com/eulogica/modernmath> on GitHub, enable Actions in the fork and run its
workflow *Check a certificate again* (`.github/workflows/recheck.yml`) with the tag. On
GitHub's machines, under your account, it verifies the signed provenance, checks out
ModernMath at the commit named in the certificate, checks that the files it read have the
SHA-256 it records, and runs `lake comparator --paranoid` again.

To check only that a certificate was issued by this workflow, download it and run

    gh attestation verify <tag>.json --repo eulogica/modernmath

To check the proofs on a computer of your own, which needs Linux with bubblewrap (the
sandbox of `lake comparator`), clone ModernMath at the commit named in the certificate and,
in `formal/lean`, run `lake update`, `lake exe cache get` and
`lake comparator --config comparator/<area>/<entry>.json --paranoid`. On Ubuntu 24.04,
which lets only privileged programs create user namespaces, bubblewrap may first need
`sudo sysctl -w kernel.apparmor_restrict_unprivileged_userns=0`, as in `certify.yml`.
