#!/usr/bin/env python3
import sys
from pathlib import Path
import yaml


def validate_yaml(path: Path) -> bool:
    try:
        with path.open() as f:
            yaml.safe_load(f)
        return True
    except Exception as e:
        print(f"YAML parse error in {path}: {e}")
        return False


def validate_markdown(path: Path) -> bool:
    try:
        text = path.read_text(encoding='utf-8')
        if len(text.strip()) == 0:
            print(f"Empty markdown file: {path}")
            return False
        return True
    except Exception as e:
        print(f"Markdown read error {path}: {e}")
        return False


def main():
    repo = Path('.')
    ok = True
    for p in repo.rglob('*.yml'):
        ok = validate_yaml(p) and ok
    for p in repo.rglob('*.yaml'):
        ok = validate_yaml(p) and ok
    for p in repo.rglob('*.md'):
        ok = validate_markdown(p) and ok

    if not ok:
        print('Docs validation failed')
        sys.exit(1)
    print('Docs validation passed')


if __name__ == '__main__':
    main()
