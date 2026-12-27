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
  and the SHA-256 of the statement, proof, configuration and local definitions;
  newer certificates also record the resolved Lake dependency manifest;
* `reviewed`: whether a person has read the Lean statements against the entry. Until a
  person has, the certificate shows that the Lean statements are proved, not that they
  say what the entry says.

To check a certificate again without installing anything, fork
<https://github.com/eulogica/modernmath> on GitHub, enable Actions in the fork and run its
workflow *Check a certificate again* (`.github/workflows/recheck.yml`) with the tag. On
GitHub's machines, under your account, it verifies signed provenance from the issuer's
main branch at the certificate's exact commit, reconciles the requested tag, declaration
names, statement texts/hashes, coverage and comparator configuration with that checkout,
checks source hashes and dependencies, and reruns the sandboxed paranoid comparator.
The optional formal-data commit selects a historical file; an optional SHA-256 input
pins its bytes. Otherwise the current branch can point to a later issuance. Archive the downloaded certificate, provenance, manifest and report.
Legacy certificates lack a complete dependency lock; the recheck can check the direct
pins, but cannot prove the original transitive resolution was identical.

To check only the provenance (not the proof or human review), download the certificate,
read its full ModernMath commit into COMMIT, and run (replace TAG with the actual tag):

    gh attestation verify TAG.json --repo eulogica/modernmath \
      --signer-workflow eulogica/modernmath/.github/workflows/certify.yml \
      --source-ref refs/heads/main --source-digest "$COMMIT" \
      --signer-digest "$COMMIT" --deny-self-hosted-runners \
      --predicate-type https://slsa.dev/provenance/v1

The reader must trust the issuer and workflow at the pinned commit. Choosing an alternate
issuer means choosing a different trust root; the result is not a canonical ModernMath
certificate. Even full kernel coverage is separate from human review of the
encyclopaedia statement. The checker does not create or update review records.

To check the proofs on a computer of your own, which needs Linux with bubblewrap (the
sandbox of `lake comparator`), clone ModernMath at the commit named in the certificate and,
in `formal/lean`, run `lake exe cache get` (preceded by `MATHLIB_NO_CACHE_ON_UPDATE=1 lake update`
only if that commit has no committed `lake-manifest.json`) and
`lake comparator --config comparator/<area>/<entry>.json --paranoid`. On Ubuntu 24.04,
which lets only privileged programs create user namespaces, bubblewrap may first need
`sudo sysctl -w kernel.apparmor_restrict_unprivileged_userns=0`, as in `certify.yml`.
