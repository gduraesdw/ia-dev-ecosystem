#!/usr/bin/env python3
import os
import json
import subprocess
import sys
from pathlib import Path
import requests


def load_event(event_path: str):
    if not event_path or not os.path.exists(event_path):
        return {}
    with open(event_path, 'r') as f:
        return json.load(f)


def run_validator(checklist_path: str) -> (int, str):
    proc = subprocess.run([sys.executable, 'scripts/checklist.py', '--path', checklist_path], capture_output=True, text=True)
    out = proc.stdout + proc.stderr
    return proc.returncode, out


def post_comment(owner: str, repo: str, issue_number: int, body: str, token: str):
    url = f"https://api.github.com/repos/{owner}/{repo}/issues/{issue_number}/comments"
    headers = {
        'Authorization': f'token {token}',
        'Accept': 'application/vnd.github.v3+json'
    }
    resp = requests.post(url, json={'body': body}, headers=headers)
    resp.raise_for_status()
    return resp.json()


def main():
    checklist_path = os.environ.get('CHECKLIST_PATH', '.github/checklist.yaml')
    event_path = os.environ.get('GITHUB_EVENT_PATH', '')
    repo_full = os.environ.get('GITHUB_REPOSITORY', '')
    token = os.environ.get('GITHUB_TOKEN')

    if not repo_full:
        print('GITHUB_REPOSITORY not set')
        sys.exit(1)

    owner, repo = repo_full.split('/')
    event = load_event(event_path)
    pr = event.get('pull_request') or {}
    number = pr.get('number')

    code, output = run_validator(checklist_path)

    status = 'SUCCESS' if code == 0 else 'FAILURE'
    body = f"**Checklist validation**: {status}\n\n```
{output}
```"

    if not token:
        print('GITHUB_TOKEN not available to post comment; printing result:')
        print(body)
        sys.exit(code)

    try:
        post_comment(owner, repo, number, body, token)
        print('Posted comment to PR')
    except Exception as e:
        print(f'Failed to post comment: {e}')
        print(body)
        sys.exit(1)

    sys.exit(code)


if __name__ == '__main__':
    main()
