import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path


def run_script(args, env=None):
    env2 = os.environ.copy()
    if env:
        env2.update(env)
    proc = subprocess.run([sys.executable] + args, capture_output=True, text=True, env=env2)
    return proc.returncode, proc.stdout + proc.stderr


def test_checklist_passes_when_items_checked(tmp_path):
    checklist = {
        "title": "Test",
        "items": [
            {"id": "t1", "label": "Run tests", "required": True}
        ]
    }
    checklist_file = tmp_path / "checklist.yaml"
    checklist_file.write_text(json.dumps(checklist).replace('"', '"'))

    # Create a fake PR event with checked item in body
    event = {"pull_request": {"body": "- [x] Run tests", "labels": []}}
    event_file = tmp_path / "event.json"
    event_file.write_text(json.dumps(event))

    code, out = run_script(["scripts/checklist.py", "--path", str(checklist_file)], env={"GITHUB_EVENT_PATH": str(event_file)})
    assert code == 0, out


def test_checklist_fails_when_missing_required(tmp_path):
    checklist = {
        "title": "Test",
        "items": [
            {"id": "t1", "label": "Run tests", "required": True}
        ]
    }
    checklist_file = tmp_path / "checklist.yaml"
    checklist_file.write_text(json.dumps(checklist).replace('"', '"'))

    event = {"pull_request": {"body": "- [ ] Run tests", "labels": []}}
    event_file = tmp_path / "event.json"
    event_file.write_text(json.dumps(event))

    code, out = run_script(["scripts/checklist.py", "--path", str(checklist_file)], env={"GITHUB_EVENT_PATH": str(event_file)})
    assert code != 0
