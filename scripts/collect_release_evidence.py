#!/usr/bin/env python3
"""Collect read-only, exact-commit KanbanFlow release candidate evidence as Markdown."""

import argparse
import datetime as dt
import hashlib
import json
import os
import re
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path


REPO = "Farhad-V/Web-KanbanFlow"
GITHUB = f"https://github.com/{REPO}"
API = f"https://api.github.com/repos/{REPO}"
SHA = re.compile(r"[0-9a-f]{40}\Z")
TAG = re.compile(r"v\d+\.\d+\.\d+\Z")
CHECKS = (
    ("Backend SQLite tests", ".github/workflows/ci.yml", "Backend Tests", "Run backend tests"),
    ("Frontend lint", ".github/workflows/ci.yml", "Frontend Build and Lint", "Run frontend lint"),
    ("Frontend session regressions", ".github/workflows/ci.yml", "Frontend Build and Lint", "Run frontend session regression tests"),
    ("Frontend TypeScript/Vite build", ".github/workflows/ci.yml", "Frontend Build and Lint", "Build frontend"),
    ("MySQL contention", ".github/workflows/mysql-isolated-verification.yml", "MySQL contention and backup recovery", "Verify genuine MySQL lock contention"),
    ("Isolated database backup/restore", ".github/workflows/mysql-isolated-verification.yml", "MySQL contention and backup recovery", "Rehearse database backup and restore"),
    ("Protected browser journeys and keyboard access", ".github/workflows/browser-acceptance.yml", "MySQL and Chromium protected journeys", "Exercise browser journeys and record candidate"),
    ("Browser evidence retention", ".github/workflows/browser-acceptance.yml", "MySQL and Chromium protected journeys", "Retain isolated evidence"),
    ("Documentation checker tests", ".github/workflows/docs.yml", "documentation", "Test documentation checker"),
    ("Documentation and release references", ".github/workflows/docs.yml", "documentation", "Validate links, preview source metadata, and published release references"),
)


def git(root, *args):
    return subprocess.check_output(["git", "-C", str(root), *args], stderr=subprocess.PIPE, timeout=60)


def git_text(root, *args):
    return git(root, *args).decode("utf-8", errors="replace").strip()


def pinned(root, candidate, path):
    return git(root, "show", f"{candidate}:{path}")


def npm_lock_summary(manifest, lock):
    root = lock.get("packages", {}).get("", {})
    fields = ("dependencies", "devDependencies", "optionalDependencies", "peerDependencies")
    return {"name": manifest.get("name"), "version": manifest.get("version"),
            "lock_version": lock.get("version"), "root_version": root.get("version"),
            "lock_format": lock.get("lockfileVersion"),
            "key_versions": {name: lock.get("packages", {}).get(f"node_modules/{name}", {}).get("version")
                             for name in ("react", "typescript", "vite", "@playwright/test")
                             if f"node_modules/{name}" in lock.get("packages", {})},
            "consistent": manifest.get("name") == lock.get("name") == root.get("name")
            and manifest.get("version") == lock.get("version") == root.get("version")
            and all(manifest.get(field, {}) == root.get(field, {}) for field in fields)}


def package_identity(root, candidate):
    paths = ("frontend/package.json", "frontend/package-lock.json", "backend/composer.json", "backend/composer.lock", "backend/package.json", "CHANGELOG.md")
    files = {path: pinned(root, candidate, path) for path in paths}
    tracked = git_text(root, "ls-tree", "-r", "--name-only", candidate).splitlines()
    npm_locks = {}
    for path in sorted(path for path in tracked if path.endswith("/package-lock.json")):
        manifest_path = str(Path(path).with_name("package.json").as_posix())
        if manifest_path not in tracked:
            raise ValueError(f"tracked npm lock lacks manifest: {path}")
        for file in (path, manifest_path):
            if file not in files:
                files[file] = pinned(root, candidate, file)
        npm_locks[path] = npm_lock_summary(json.loads(files[manifest_path]), json.loads(files[path]))
    frontend = npm_locks["frontend/package-lock.json"]
    composer = json.loads(files[paths[2]])
    composer_lock = json.loads(files[paths[3]])
    backend_npm = json.loads(files[paths[4]])
    changelog = files[paths[5]].decode("utf-8", errors="replace")
    version_heading = re.search(r"^##\s+\[?v?(\d+\.\d+\.\d+)", changelog, re.M)
    versions = {"frontend manifest": frontend["version"], "npm lock": frontend["lock_version"],
                "npm lock root": frontend["root_version"],
                "current changelog heading": version_heading[1] if version_heading else None}
    names = {package["name"]: package["version"] for package in composer_lock["packages"] + composer_lock["packages-dev"]}
    return {"versions": versions, "consistent": None not in versions.values() and len(set(versions.values())) == 1
            and all(lock["consistent"] for lock in npm_locks.values()),
            "npm_locks": npm_locks, "composer_hash": composer_lock.get("content-hash"), "php_requirement": composer["require"].get("php"),
            "composer_version": composer.get("version"), "backend_npm_version": backend_npm.get("version"),
            "backend_npm_lock": "backend/package-lock.json" in npm_locks,
            "locked_versions": {name: names.get(name) for name in ("laravel/framework", "laravel/sanctum", "phpunit/phpunit")},
            "hashes": {path: hashlib.sha256(data).hexdigest() for path, data in files.items()}}


def api_request(path, params):
    url = f"{API}/{path}?{urllib.parse.urlencode(params)}"
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "KanbanFlow-release-evidence"}
    if os.environ.get("GITHUB_TOKEN"):
        headers["Authorization"] = f"Bearer {os.environ['GITHUB_TOKEN']}"
    request = urllib.request.Request(url, headers=headers)
    for attempt in range(3):
        try:
            with urllib.request.urlopen(request, timeout=30) as response:
                return json.load(response)
        except urllib.error.HTTPError as error:
            if attempt == 2 or error.code not in {502, 503, 504}:
                raise
            print(f"GitHub API HTTP {error.code}, retrying read ({attempt + 1}/2).", file=sys.stderr)
            time.sleep(2 ** attempt)


def api_pages(path, key=None, **params):
    page = 1
    while True:
        payload = api_request(path, {**params, "page": page, "per_page": 100})
        rows = payload[key] if key else payload
        if not isinstance(rows, list):
            raise ValueError(f"unexpected list response for {path}")
        yield from rows
        if len(rows) < 100:
            return
        page += 1


def parse_refs(output):
    return {ref: sha for line in output.splitlines() if line for sha, ref in [line.split("\t", 1)]}


def stable_releases(rows):
    return {row["tag_name"]: row for row in rows if not row["draft"] and not row["prerelease"]
            and row["published_at"] and TAG.fullmatch(row["tag_name"])}


def exact_runs(rows, candidate):
    result = {}
    for run in rows:
        # Never use a PR merge-candidate, different main revision, or older
        # successful run as a substitute for the selected integrated candidate.
        if run.get("head_sha") != candidate or run.get("event") != "push" or run.get("head_branch") != "main":
            continue
        path = run.get("path", "").split("@", 1)[0]
        if not path:
            continue
        current = result.get(path)
        if current is None or (run.get("created_at", ""), run["id"]) > (current.get("created_at", ""), current["id"]):
            result[path] = run
    return result


def result_state(status, conclusion):
    if status != "completed":
        return "BLOCKED"
    if conclusion == "success":
        return "PASSED"
    if conclusion in {"failure", "timed_out", "startup_failure"}:
        return "FAILED"
    if conclusion in {"skipped", "neutral"}:
        return "SKIPPED"
    return "BLOCKED"  # cancelled, stale, action_required, missing/unknown


def check_result(spec, runs, jobs_by_run):
    label, path, job_name, step_name = spec
    run = runs.get(path)
    if run is None:
        return label, "BLOCKED", f"No exact main push run for `{path}`."
    run_url = f"{GITHUB}/actions/runs/{run['id']}"
    run_state = result_state(run.get("status"), run.get("conclusion"))
    run_link = f"[run {run['id']}]({run_url}) ({run_state}; attempt {run.get('run_attempt', '?')})"
    if run["id"] not in jobs_by_run:
        return label, "BLOCKED", f"{run_link}; jobs unavailable."
    jobs = [job for job in jobs_by_run[run["id"]] if job.get("name") == job_name]
    if len(jobs) != 1:
        return label, "BLOCKED", f"{run_link}; expected one job `{job_name}`, observed {len(jobs)}."
    job = jobs[0]
    if job.get("head_sha") != run.get("head_sha") or job.get("run_id") != run["id"] or job.get("run_attempt") != run.get("run_attempt"):
        return label, "BLOCKED", f"{run_link}; returned job identity does not match the exact run attempt and head."
    job_url = f"{run_url}/job/{job['id']}"
    job_state = result_state(job.get("status"), job.get("conclusion"))
    step = next((step for step in job.get("steps", []) if step.get("name") == step_name), None)
    link = f"{run_link}; [job {job['id']}]({job_url}) ({job_state})"
    if not step:
        return label, "BLOCKED", f"{link}; expected step `{step_name}` unavailable."
    step_state = result_state(step.get("status"), step.get("conclusion"))
    # A passing step is still useful evidence, but do not claim a fully green
    # required workflow if its job or run has a different terminal outcome.
    if step_state == "PASSED" and (run_state != "PASSED" or job_state != "PASSED"):
        return label, "BLOCKED", f"{link}; step `{step_name}` passed, but complete job/run success is not established."
    return label, step_state, f"{link}; step `{step_name}`: {step.get('status')}/{step.get('conclusion')}."


def browser_retention_result(result, run, artifacts):
    label, state, evidence = result
    if state != "PASSED":
        return result
    matches = []
    for artifact in artifacts:
        origin = artifact.get("workflow_run") or {}
        if (artifact.get("name") == "isolated-browser-evidence" and not artifact.get("expired")
                and artifact.get("size_in_bytes", 0) > 0 and origin.get("id") == run["id"]
                and origin.get("head_sha") == run["head_sha"]
                and run.get("run_started_at") and artifact.get("created_at", "") >= run["run_started_at"]):
            matches.append(artifact)
    if len(matches) != 1:
        return label, "BLOCKED", f"{evidence} No unique, nonempty, unexpired browser artifact from the exact run attempt was observed."
    artifact = matches[0]
    return label, "PASSED", f"{evidence} [Artifact {artifact['id']}]({GITHUB}/actions/runs/{run['id']}/artifacts/{artifact['id']}); {artifact['size_in_bytes']} bytes; expires UTC {artifact['expires_at']}."


def table(rows):
    return "\n".join("| " + " | ".join(str(cell).replace("|", "\\|").replace("\n", " ") for cell in row) + " |" for row in rows)


def collect(root, candidate, baseline, proposed):
    if git_text(root, "rev-parse", "--verify", f"{candidate}^{{commit}}") != candidate:
        raise ValueError("candidate is not an exact local commit SHA")
    baseline_ref = git_text(root, "rev-parse", "--verify", f"refs/tags/{baseline}")
    baseline_sha = git_text(root, "rev-parse", "--verify", f"{baseline}^{{commit}}")
    if subprocess.run(["git", "-C", str(root), "merge-base", "--is-ancestor", baseline_sha, candidate], check=False).returncode:
        raise ValueError("baseline tag commit is not an ancestor of candidate; fetch complete history and choose a valid baseline")
    identity = package_identity(root, candidate)
    changed = git_text(root, "diff", "--name-only", baseline_sha, candidate).splitlines()
    migration_paths = [path for path in changed if path.startswith("backend/database/migrations/")]
    configuration_paths = [path for path in changed if path.startswith("backend/config/") or path in ("backend/.env.example", "frontend/.env.example")]
    dependency_paths = [path for path in changed if path in identity["hashes"] and path != "CHANGELOG.md"]
    notes = []
    refs, releases, runs, jobs = {}, {}, {}, {}
    visible_release_tags = set()
    try:
        refs = parse_refs(git_text(root, "ls-remote", f"{GITHUB}.git", "refs/heads/main", "refs/tags/*"))
    except (OSError, subprocess.SubprocessError) as error:
        notes.append(f"Remote main/tag identity unavailable ({type(error).__name__}); retry after restoring read access.")
    try:
        release_rows = list(api_pages("releases"))
        releases = stable_releases(release_rows)
        visible_release_tags = {row["tag_name"] for row in release_rows}
    except (OSError, ValueError, KeyError) as error:
        notes.append(f"GitHub published release list unavailable ({type(error).__name__}); do not infer publication state.")
    try:
        runs = exact_runs(api_pages("actions/runs", "workflow_runs", event="push", head_sha=candidate), candidate)
        for run in runs.values():
            try:
                # Fetch the exact attempt, not a potentially superseding rerun.
                jobs[run["id"]] = list(api_pages(f"actions/runs/{run['id']}/attempts/{run['run_attempt']}/jobs", "jobs"))
            except (OSError, ValueError, KeyError) as error:
                notes.append(f"Run {run['id']} job details unavailable ({type(error).__name__}).")
    except (OSError, ValueError, KeyError) as error:
        notes.append(f"Exact main push workflow lookup unavailable ({type(error).__name__}).")
    checks = [check_result(spec, runs, jobs) for spec in CHECKS]
    retention_index = next(i for i, spec in enumerate(CHECKS) if spec[0] == "Browser evidence retention")
    if checks[retention_index][1] == "PASSED":
        browser_run = runs[".github/workflows/browser-acceptance.yml"]
        try:
            artifacts = list(api_pages(f"actions/runs/{browser_run['id']}/artifacts", "artifacts"))
            checks[retention_index] = browser_retention_result(checks[retention_index], browser_run, artifacts)
        except (OSError, ValueError, KeyError) as error:
            notes.append(f"Run {browser_run['id']} artifact metadata unavailable ({type(error).__name__}).")
            checks[retention_index] = browser_retention_result(checks[retention_index], browser_run, [])
    tag_ref = refs.get(f"refs/tags/{baseline}")
    tag_commit = refs.get(f"refs/tags/{baseline}^{{}}", tag_ref)
    baseline_release = releases.get(baseline)
    latest_published = max(releases, key=lambda version: tuple(map(int, version[1:].split("."))), default=None)
    remote_baseline_matches = tag_ref == baseline_ref and tag_commit == baseline_sha and baseline_release is not None and latest_published == baseline
    main_matches = refs.get("refs/heads/main") == candidate
    local_tags = set(git_text(root, "tag", "--list").splitlines())
    proposed_available = bool(proposed and refs and releases and proposed not in local_tags and f"refs/tags/{proposed}" not in refs and proposed not in visible_release_tags)
    proposed_version_matches = bool(proposed and identity["consistent"] and proposed[1:] == identity["versions"]["frontend manifest"])
    lines = [f"# KanbanFlow candidate evidence — `{candidate[:12]}`", "", f"- Collected (UTC): {dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds')}",
             f"- Exact tested candidate: [`{candidate}`]({GITHUB}/commit/{candidate})",
             f"- Previous baseline: [`{baseline}`]({GITHUB}/tree/{baseline}) → `{baseline_sha}`",
             f"- Remote main at lookup: `{refs.get('refs/heads/main', 'unavailable')}` ({'PASSED' if main_matches else 'BLOCKED: differs/unavailable'})",
             f"- Baseline remote tag and published stable release: {'PASSED' if remote_baseline_matches else 'BLOCKED'}; local tag object/ref `{baseline_ref}`, remote tag object/ref `{tag_ref or 'unavailable'}`, remote peeled/source SHA `{tag_commit or 'unavailable'}`; published UTC `{baseline_release['published_at'] if baseline_release else 'unavailable'}`; latest observed stable release `{latest_published or 'unavailable'}`.",
             f"- Proposed new tag: `{proposed or 'not selected'}`; unused local/remote tag and visible release name check: {'PASSED' if proposed_available else 'BLOCKED'}; release-version metadata alignment: {'PASSED' if proposed_version_matches else 'BLOCKED'}. Owner must also confirm any non-public draft before publication.",
             "- Evidence applies to the exact candidate above, not the later commit that may store this record. No new release, tag, or deployment is created by collection.",
             "", "## Package, lockfile, and changelog identity", "", f"Internal version/dependency declaration consistency: **{'PASSED' if identity['consistent'] else 'FAILED'}**.", "",
             table([("Metadata", "Observed value at candidate"), ("---", "---"), *identity["versions"].items(),
                    ("Composer content-hash", identity["composer_hash"]), ("PHP manifest requirement", identity["php_requirement"]),
                    ("Composer root version", identity["composer_version"] or "not declared"), ("Backend npm root version", identity["backend_npm_version"] or "not declared"),
                    ("Backend npm lockfile tracked", identity["backend_npm_lock"]), *identity["locked_versions"].items()]), "",
             table([("Tracked npm lockfile", "Package", "Root version", "Lock format", "Manifest alignment", "Selected locked dependencies"), ("---", "---", "---", "---", "---", "---"),
                    *((f"`{path}`", lock["name"], lock["version"] or "not declared", lock["lock_format"], "PASSED" if lock["consistent"] else "FAILED", ", ".join(f"{name} {version}" for name, version in lock["key_versions"].items()) or "—") for path, lock in identity["npm_locks"].items())]), "",
             table([("Pinned tracked file", "SHA-256"), ("---", "---"), *((f"`{path}`", f"`{digest}`") for path, digest in identity["hashes"].items())]), "",
             "These are committed source identities, not claims about installed production dependencies. Backend npm assets are not covered by the frontend build workflow.", "",
             "## Upgrade and change review", "", f"Baseline comparison: [{baseline} → exact candidate]({GITHUB}/compare/{baseline}...{candidate}) ({len(changed)} changed paths).", "",
             f"- Schema migration paths changed: {', '.join(f'`{path}`' for path in migration_paths) or 'none'}.",
             f"- Configuration paths changed: {', '.join(f'`{path}`' for path in configuration_paths) or 'none'}.",
             f"- Dependency manifest/lockfile paths changed: {', '.join(f'`{path}`' for path in dependency_paths) or 'none'}.",
             "- Path inventory is not a compatibility verdict. Review API/authorization, environment, dependencies, migration effects, data/key protection, rebuild and rollback explicitly for the target.",
             "", "## Exact main push verification", "", table([("Check", "State", "Fresh evidence"), ("---", "---", "---"), *checks]), "",
             "PASSED = required step, job and run completed successfully. FAILED = observed failure. SKIPPED = explicitly skipped/neutral step. BLOCKED = missing, incomplete, unverified or cancelled evidence. No historical test counts are copied. Source-only runs do not establish production operation.",
             "", "## Manual review and decision", "", table([("Gate", "State", "Reason / required action"), ("---", "---", "---"),
                    ("Target hosting and runtime compatibility", "BLOCKED", "Identify the target and approved configuration, assess upgrade/restart and migration effects."),
                    ("Target-specific backup and rollback", "BLOCKED", "Isolated database rehearsal does not cover target keys, file storage, retention, off-site protection, restored runtime, or production recovery objectives."),
                    ("Production deployment / smoke", "SKIPPED", "No deployment authorized or performed; collect separately if approved."),
                    ("Record explicit release approval", "BLOCKED", "Collector cannot infer owner acceptance or publication authorization; choose version and review residual risks.")]),
             "", "**Release decision: BLOCKED — do not tag, publish, or deploy solely from this evidence.**", "", "The source candidate must undergo separate scope/compatibility and approval review. If the candidate or metadata changes, rerun against the new exact commit. No prior passing run transfers automatically."
             ]
    if notes:
        lines.extend(["", "## Collection limitations", "", *(f"- {note}" for note in notes)])
    success = not notes and main_matches and remote_baseline_matches and identity["consistent"] and all(state == "PASSED" for _, state, _ in checks)
    return "\n".join(lines) + "\n", success


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--candidate", required=True, help="full commit SHA tested by main push workflows")
    parser.add_argument("--baseline", required=True, help="previous published stable tag")
    parser.add_argument("--proposed-tag", help="optional agreed new stable tag; never created by this command")
    args = parser.parse_args(argv)
    if not SHA.fullmatch(args.candidate) or not TAG.fullmatch(args.baseline) or (args.proposed_tag and not TAG.fullmatch(args.proposed_tag)):
        parser.error("candidate must be a full lowercase SHA and tag(s) must be stable vMAJOR.MINOR.PATCH")
    try:
        record, success = collect(Path(__file__).resolve().parents[1], args.candidate, args.baseline, args.proposed_tag)
    except (OSError, ValueError, KeyError, subprocess.SubprocessError) as error:
        print(f"Collection failed: {error}", file=sys.stderr)
        return 2
    print(record, end="")
    return 0 if success else 1


if __name__ == "__main__":
    sys.exit(main())
