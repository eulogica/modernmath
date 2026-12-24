#!/usr/bin/env bash
# The checks of ModernMath's Lean library (formal/README.md, "The checks of the Lean code"),
# as the job lean-library of .github/workflows/certify.yml runs them. Run it from anywhere,
# after `lake exe cache get` in formal/lean:
#
#     bash formal/lean/scripts/check.sh
#
# It runs them all, so that one run shows every problem, except that nothing can be read from
# a library that does not build.
set -uo pipefail
cd "$(dirname "$0")/.."

failed=()
check() { # check NAME COMMAND...
  local name=$1
  shift
  echo "== $name"
  "$@" || failed+=("$name")
}

# 1. The build, with Mathlib's standard linters and every warning an error (lakefile.toml).
echo "== build"
lake build || { echo "The library does not build." >&2; exit 1; }

# 2. The module system, the axioms, the names and the headers.
check "audit of the proofs" lake env lean --run scripts/Audit.lean proofs
check "audit of the statements" lake env lean --run scripts/Audit.lean statements

# 3. Mathlib's environment linters (simp lemmas, unused arguments, missing docstrings, ...),
#    with Batteries' own runner. It lints what one module imports, so each file is given: no
#    module can import them all, since a statement file and its proof file share their names.
#    Each has a process of its own, since the runner stops at the first file with a finding,
#    and one process for all takes more memory with every file.
mapfile -t modules < <(find ModernMath -name '*.lean' | LC_ALL=C sort | sed 's/\.lean$//; s#/#.#g')
lint_each() {
  local module status=0
  for module in "${modules[@]}"; do
    lake exe runLinter --no-build "$module" || status=1
  done
  return "$status"
}
check "environment linters" lint_each

# 4. Mathlib's text linters. They lint the files that the modules they are given import, if
#    these are in the package of one of those modules: hence a list of all imports, made for
#    the purpose under a name of its own, and a module of the library beside it.
list=$(mktemp -d "$PWD/.lake/lint.XXXXXX")
trap 'rm -rf "$list"' EXIT
mkdir "$list/ModernMathLint"
printf 'import %s\n' "${modules[@]}" > "$list/ModernMathLint/All.lean"
check "text linters" env LEAN_SRC_PATH="$list" lake exe lint-style ModernMathLint.All "${modules[0]}"

if ((${#failed[@]})); then
  echo "Failed: ${failed[*]}" >&2
  exit 1
fi
echo "All checks of the Lean library passed (${#modules[@]} files)."
