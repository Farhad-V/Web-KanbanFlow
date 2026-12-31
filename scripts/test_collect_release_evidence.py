import unittest
from collect_release_evidence import browser_retention_result, check_result, exact_runs, npm_lock_summary, parse_refs, result_state, stable_releases


class EvidenceTests(unittest.TestCase):
    candidate = "a" * 40
    path = ".github/workflows/ci.yml"
    spec = ("Backend", path, "Backend Tests", "Run backend tests")

    def run_record(self, **changes):
        record = dict(id=10, path=self.path, head_sha=self.candidate, event="push", head_branch="main", status="completed", conclusion="success", run_attempt=2, created_at="2026-12-31T12:00:00Z")
        record.update(changes)
        return record

    def job_record(self, **changes):
        record = dict(id=20, name="Backend Tests", head_sha=self.candidate, run_id=10, run_attempt=2, status="completed", conclusion="success", steps=[dict(name="Run backend tests", status="completed", conclusion="success")])
        record.update(changes)
        return record

    def test_exact_main_push_selects_latest_and_refuses_other_sha_or_event(self):
        old = self.run_record(id=9, created_at="2026-12-30T12:00:00Z")
        current = self.run_record()
        wrong_sha = self.run_record(id=11, head_sha="b" * 40)
        pr = self.run_record(id=12, event="pull_request")
        wrong_branch = self.run_record(id=13, head_branch="topic")
        self.assertEqual(exact_runs([old, current, wrong_sha, pr, wrong_branch], self.candidate), {self.path: current})
        latest_pending = self.run_record(id=14, created_at="2026-12-31T12:10:00Z", status="queued", conclusion=None)
        self.assertEqual(exact_runs([current, latest_pending], self.candidate), {self.path: latest_pending})

    def test_pass_requires_exact_named_step_job_and_complete_run(self):
        run = self.run_record()
        job = self.job_record()
        _, state, evidence = check_result(self.spec, {self.path: run}, {10: [job]})
        self.assertEqual(state, "PASSED")
        self.assertIn("/runs/10/job/20", evidence)
        self.assertIn("attempt 2", evidence)
        self.assertEqual(check_result(self.spec, {}, {})[1], "BLOCKED")
        self.assertEqual(check_result(self.spec, {self.path: run}, {})[1], "BLOCKED")
        self.assertEqual(check_result(self.spec, {self.path: run}, {10: [self.job_record(steps=[])]})[1], "BLOCKED")
        self.assertEqual(check_result(self.spec, {self.path: run}, {10: [self.job_record(head_sha="b" * 40)]})[1], "BLOCKED")
        self.assertEqual(check_result(self.spec, {self.path: run}, {10: [self.job_record(run_attempt=1)]})[1], "BLOCKED")
        failed_run = self.run_record(conclusion="failure")
        self.assertEqual(check_result(self.spec, {self.path: failed_run}, {10: [job]})[1], "BLOCKED")

    def test_preserves_failure_skip_blocked_and_pending(self):
        run = self.run_record()
        for conclusion, expected in (("failure", "FAILED"), ("skipped", "SKIPPED"), ("cancelled", "BLOCKED"), (None, "BLOCKED")):
            job = self.job_record(steps=[dict(name="Run backend tests", status="completed", conclusion=conclusion)])
            self.assertEqual(check_result(self.spec, {self.path: run}, {10: [job]})[1], expected)
        self.assertEqual(result_state("in_progress", None), "BLOCKED")
        self.assertEqual(result_state("completed", "timed_out"), "FAILED")

    def test_all_npm_lock_roots_match_manifest_versions_and_declarations(self):
        manifest = {"name": "private-test-harness", "devDependencies": {"playwright": "1.66.1"}}
        lock = {"name": "private-test-harness", "lockfileVersion": 3, "packages": {"": dict(manifest)}}
        self.assertTrue(npm_lock_summary(manifest, lock)["consistent"])
        self.assertFalse(npm_lock_summary({**manifest, "devDependencies": {"playwright": "1.66.2"}}, lock)["consistent"])
        self.assertFalse(npm_lock_summary({**manifest, "version": "0.1.0"}, lock)["consistent"])

    def test_artifact_retention_requires_actual_fresh_nonempty_exact_run_metadata(self):
        result = ("Browser evidence retention", "PASSED", "upload step passed")
        run = self.run_record(run_started_at="2026-12-31T12:00:00Z")
        artifact = dict(id=30, name="isolated-browser-evidence", expired=False, size_in_bytes=100,
                        created_at="2026-12-31T12:01:00Z", expires_at="2027-01-07T12:01:00Z",
                        workflow_run=dict(id=10, head_sha=self.candidate))
        self.assertEqual(browser_retention_result(result, run, [artifact])[1], "PASSED")
        self.assertEqual(browser_retention_result(result, run, [])[1], "BLOCKED")
        self.assertEqual(browser_retention_result(result, run, [{**artifact, "expired": True}])[1], "BLOCKED")
        self.assertEqual(browser_retention_result(result, run, [{**artifact, "size_in_bytes": 0}])[1], "BLOCKED")
        self.assertEqual(browser_retention_result(result, run, [{**artifact, "created_at": "2026-12-30T12:00:00Z"}])[1], "BLOCKED")
        self.assertEqual(browser_retention_result(result, run, [{**artifact, "workflow_run": {"id": 10, "head_sha": "b" * 40}}])[1], "BLOCKED")

    def test_published_records_and_peeled_tag_refs_are_distinct(self):
        release = dict(tag_name="v1.2.0", draft=False, prerelease=False, published_at="2026-10-11T16:08:19Z")
        rows = [release, {**release, "tag_name": "v1.3.0", "draft": True}, {**release, "tag_name": "v1.3.0-beta", "prerelease": True}]
        self.assertEqual(stable_releases(rows), {"v1.2.0": release})
        refs = parse_refs("tag-object\trefs/tags/v1.2.0\nsource-commit\trefs/tags/v1.2.0^{}\nmain-commit\trefs/heads/main\n")
        self.assertEqual(refs["refs/tags/v1.2.0^{}"], "source-commit")
        self.assertEqual(refs["refs/tags/v1.2.0"], "tag-object")


if __name__ == "__main__":
    unittest.main()
