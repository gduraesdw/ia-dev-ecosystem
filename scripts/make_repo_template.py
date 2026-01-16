#!/usr/bin/env python3
"""Mark a GitHub repository as a Template repository.

Usage:
  export GITHUB_TOKEN=ghp_...
  python scripts/make_repo_template.py --owner myorg --repo myrepo

This script requires a personal access token with `repo` scope (or appropriate org permissions).
"""
import argparse
import os
import sys
import requests


def make_template(owner: str, repo: str, token: str) -> int:
    url = f"https://api.github.com/repos/{owner}/{repo}"
    headers = {
        "Authorization": f"token {token}",
        "Accept": "application/vnd.github.v3+json",
    }
    payload = {"is_template": True}
    r = requests.patch(url, json=payload, headers=headers)
    if r.status_code in (200, 201):
        print(f"Repository {owner}/{repo} marked as template.")
        return 0
    else:
        print(f"Failed to mark as template: {r.status_code} {r.text}")
        return 2


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--owner", required=True, help="Repository owner (user or org)")
    p.add_argument("--repo", required=True, help="Repository name")
    args = p.parse_args()

    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if not token:
        print("GITHUB_TOKEN or GH_TOKEN environment variable is required.")
        sys.exit(1)

    sys.exit(make_template(args.owner, args.repo, token))


if __name__ == '__main__':
    main()
