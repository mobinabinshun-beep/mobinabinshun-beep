#!/usr/bin/env python3
"""Resolve exact-SHA Emergency Machine QA, Integrity and No-Deploy evidence."""
import argparse
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path


REPOSITORY = "mobinabinshun-beep/Emergency-Live-Pack"
WORKFLOWS = {
    "machineQa": ("emergency-machine-qa.yml", "machineQaRunId"),
    "integrity": ("emergency-candidate-validation.yml", "integrityRunId"),
    "noDeployGuard": ("deploy-emergency-pages.yml", "noDeployGuardRunId"),
}


def request_json(url, token=""):
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "NUGS-Exact-Emergency-QA-Evidence",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    if token:
        headers["Authorization"] = "Bearer " + token
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=25) as response:
            return json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        if token and exc.code in (403, 404):
            return request_json(url, "")
        raise


def select_exact_success_run(runs, candidate_sha, branch, expected_run_id):
    expected_run_id = int(expected_run_id)
    matches = [
        run for run in runs
        if run.get("head_sha") == candidate_sha
        and run.get("head_branch") == branch
        and run.get("event") == "push"
        and run.get("status") == "completed"
        and run.get("conclusion") == "success"
        and int(run.get("id", 0)) == expected_run_id
    ]
    if len(matches) != 1:
        raise ValueError(
            f"Expected successful run {expected_run_id} for {branch}@{candidate_sha}; "
            f"found {len(matches)} exact matches"
        )
    run = matches[0]
    return {
        "status": "success",
        "runId": int(run["id"]),
        "headSha": run["head_sha"],
        "branch": run["head_branch"],
        "event": run["event"],
        "url": run["html_url"],
    }


def resolve(manifest, token=""):
    emergency = manifest.get("emergency") or {}
    branch = emergency.get("candidateBranch")
    candidate_sha = emergency.get("packCommit")
    if not branch or not candidate_sha or len(candidate_sha) != 40:
        raise ValueError("Product manifest is missing candidate branch or exact SHA")
    encoded_branch = urllib.parse.quote(branch, safe="")
    ref = request_json(
        f"https://api.github.com/repos/{REPOSITORY}/branches/{encoded_branch}",
        token,
    )
    if (ref.get("commit") or {}).get("sha") != candidate_sha:
        raise ValueError("Emergency candidate branch no longer points at the Product-pinned SHA")

    evidence = {"candidateCommit": candidate_sha, "candidateBranch": branch}
    for key, (workflow_file, run_id_field) in WORKFLOWS.items():
        expected_id = emergency.get(run_id_field)
        if not expected_id:
            raise ValueError(f"Product manifest is missing {run_id_field}")
        query = urllib.parse.urlencode({"branch": branch, "event": "push", "per_page": 100})
        data = request_json(
            f"https://api.github.com/repos/{REPOSITORY}/actions/workflows/{workflow_file}/runs?{query}",
            token,
        )
        evidence[key] = select_exact_success_run(
            data.get("workflow_runs", []), candidate_sha, branch, expected_id
        )
    return evidence


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", required=True)
    parser.add_argument("--out", required=True)
    args = parser.parse_args()
    try:
        manifest = json.loads(Path(args.manifest).read_text(encoding="utf-8"))
        evidence = resolve(manifest, os.environ.get("GH_TOKEN", ""))
        Path(args.out).parent.mkdir(parents=True, exist_ok=True)
        Path(args.out).write_text(json.dumps(evidence, indent=2) + "\n", encoding="utf-8")
        print(json.dumps(evidence, indent=2))
    except Exception as exc:
        print(f"EMERGENCY-QA-EVIDENCE-FAILED: {type(exc).__name__}: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
