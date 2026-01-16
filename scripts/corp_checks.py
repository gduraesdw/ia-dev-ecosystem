#!/usr/bin/env python3
import os
import json
import sys
from pathlib import Path


def load_event(path: str):
    if not path or not os.path.exists(path):
        return {}
    with open(path, 'r') as f:
        return json.load(f)


def main():
    event_path = os.environ.get('GITHUB_EVENT_PATH', '')
    event = load_event(event_path)
    pr = event.get('pull_request') or {}
    labels = [l.get('name','') for l in pr.get('labels', [])]

    required_label = 'compliance-approved'
    if required_label not in labels:
        print(f'Missing required label: {required_label}')
        sys.exit(2)

    # Example extra check: ensure a security scan report exists
    scan_report = Path('scans/security-scan-report.md')
    if not scan_report.exists():
        print('Missing security scan report: scans/security-scan-report.md')
        sys.exit(3)

    print('Corporate checks passed')


if __name__ == '__main__':
    main()
