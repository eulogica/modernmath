"""Static checks of the permissions and trust boundaries of the workflows that issue,
recheck and read certificates. They parse the YAML; they do not run GitHub Actions, and
they cannot show what GitHub grants at run time (for example to fork pull requests).

  python3 -m unittest discover -s formal/tools/tests -p 'test_workflow_policy.py'
"""
import re
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[3]
WORKFLOWS = ROOT / ".github" / "workflows"
WRITE_SCOPES = {"contents", "id-token", "attestations", "pages", "packages", "actions",
                "pull-requests", "issues", "deployments", "statuses", "checks"}


def load(name):
    # BaseLoader keeps `on` a string key (YAML 1.1 would read it as True).
    return yaml.load((WORKFLOWS / name).read_text(encoding="utf-8"), Loader=yaml.BaseLoader)


def writes(permissions):
    if permissions in ("write-all",):
        return set(WRITE_SCOPES)
    return {k for k, v in (permissions or {}).items() if v == "write"}


def steps(job):
    return job.get("steps", [])


def uses(job):
    return [s["uses"] for s in steps(job) if "uses" in s]


def runs(job):
    return "\n".join(s.get("run", "") for s in steps(job))


class RecheckPolicy(unittest.TestCase):
    def setUp(self):
        self.w = load("recheck.yml")

    def test_read_only(self):
        self.assertEqual(self.w["permissions"], {"contents": "read", "attestations": "read"})
        for job in self.w["jobs"].values():
            self.assertNotIn("permissions", job)

    def test_no_persisted_credentials(self):
        for s in steps(self.w["jobs"]["recheck"]):
            if s.get("uses", "").startswith("actions/checkout@"):
                self.assertEqual(s["with"]["persist-credentials"], "false")

    def test_provenance_before_historical_checkout(self):
        names = [s.get("name", s.get("uses", "")) for s in steps(self.w["jobs"]["recheck"])]
        prov = next(i for i, n in enumerate(names) if "provenance" in n.lower())
        hist = next(i for i, n in enumerate(names) if "authenticated commit" in n.lower())
        self.assertLess(prov, hist)

    def test_strict_policy_flags(self):
        body = runs(self.w["jobs"]["recheck"])
        for flag in ("--signer-workflow", "--source-ref refs/heads/main", "--source-digest",
                     "--signer-digest", "--deny-self-hosted-runners", "--predicate-type"):
            self.assertIn(flag, body)

    def test_post_update_hook_disabled(self):
        self.assertEqual(self.w["jobs"]["recheck"]["env"]["MATHLIB_NO_CACHE_ON_UPDATE"], "1")

    def test_registry_from_verifier_checkout(self):
        self.assertIn("checker/latex/tags", self.w["jobs"]["recheck"]["env"]["REGISTRY"])


class CertifyPolicy(unittest.TestCase):
    def setUp(self):
        self.w = load("certify.yml")

    def test_workflow_scope_read_only(self):
        self.assertEqual(writes(self.w["permissions"]), set())

    def test_only_publisher_writes_and_only_on_main(self):
        for name, job in self.w["jobs"].items():
            if name == "publish":
                self.assertEqual(writes(job["permissions"]),
                                 {"contents", "id-token", "attestations"})
                self.assertIn("refs/heads/main", job["if"])
                self.assertNotIn("pull_request", job["if"].replace("!= 'pull_request'", ""))
            else:
                self.assertEqual(writes(job.get("permissions")), set(), name)

    def test_publisher_runs_no_lean(self):
        body = runs(self.w["jobs"]["publish"])
        for tool in ("lake ", "lean ", "elan", "certify.py", "pip "):
            self.assertNotIn(tool, body)

    def test_publisher_checks_before_signing(self):
        names = [s.get("name", s.get("uses", "")) for s in steps(self.w["jobs"]["publish"])]
        check = names.index("Check what is about to be signed")
        sign = next(i for i, n in enumerate(names) if "attest" in n.lower() or "Sign" in n)
        self.assertLess(check, sign)

    def test_signing_needs_successful_certification(self):
        self.assertEqual(self.w["jobs"]["publish"]["needs"], "certify")

    def test_builders_do_not_persist_credentials(self):
        for name in ("lean-library", "certify"):
            for s in steps(self.w["jobs"][name]):
                if s.get("uses", "").startswith("actions/checkout@"):
                    self.assertEqual(s["with"]["persist-credentials"], "false")

    def test_post_update_hook_disabled(self):
        self.assertEqual(self.w["env"]["MATHLIB_NO_CACHE_ON_UPDATE"], "1")

    def test_issuer_uses_committed_manifest_and_checks_before_cache(self):
        body = runs(self.w["jobs"]["certify"])
        self.assertNotIn("lake update", body)
        self.assertLess(body.index("lake env true"), body.index("dependency_lock("))
        self.assertLess(body.index("dependency_lock("), body.index("lake exe cache get"))


class RecheckManifestPolicy(unittest.TestCase):
    def test_committed_manifest_preferred_to_lake_update(self):
        body = runs(load("recheck.yml")["jobs"]["recheck"]) if "recheck" in load("recheck.yml")["jobs"] \
            else "\n".join(runs(j) for j in load("recheck.yml")["jobs"].values())
        self.assertIn("git ls-files --error-unmatch lake-manifest.json", body)
        self.assertLess(body.index("git ls-files --error-unmatch lake-manifest.json"),
                        body.index("lake update"))
        self.assertLess(body.index("lake update"), body.index("lake exe cache get"))


class BuildPolicy(unittest.TestCase):
    def setUp(self):
        self.w = load("build.yml")

    def test_build_job_cannot_write_or_mint_tokens(self):
        self.assertEqual(writes(self.w["permissions"]), set())
        self.assertEqual(self.w["permissions"].get("attestations"), "read")
        self.assertNotIn("permissions", self.w["jobs"]["build"])

    def test_deploy_job_alone_writes_pages(self):
        self.assertEqual(writes(self.w["jobs"]["deploy"]["permissions"]), {"pages", "id-token"})
        self.assertEqual(uses(self.w["jobs"]["deploy"]),
                         [u for u in uses(self.w["jobs"]["deploy"]) if "deploy-pages" in u])

    def test_certificates_authenticated_before_use(self):
        body = runs(self.w["jobs"]["build"])
        verify = body.index("verify_certificates.py")
        self.assertLess(verify, body.index("latex/tools/status.py"))
        self.assertLess(verify, body.index("site_map.py"))
        self.assertIn("certificates/[0-9A-Z][0-9A-Z][0-9A-Z][0-9A-Z].json", body)


class PinnedActions(unittest.TestCase):
    def test_certificate_workflows_pin_actions_by_sha(self):
        for name in ("recheck.yml", "certify.yml"):
            for job in load(name)["jobs"].values():
                for u in uses(job):
                    self.assertRegex(u, r"@[0-9a-f]{40}$", f"{name}: {u}")


if __name__ == "__main__":
    unittest.main()
