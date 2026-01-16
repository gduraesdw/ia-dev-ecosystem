#!/usr/bin/env python3
"""
Validador de Checklist para Pull Requests.

Este script valida se os itens obrigatórios do checklist estão marcados
no corpo do Pull Request.
"""
import argparse
import json
import os
import re
import sys
from pathlib import Path

import yaml
from jsonschema import validate, ValidationError


def normalize(s: str) -> str:
    """Normaliza uma string para comparação (minúsculas, sem caracteres especiais)."""
    return re.sub(r"[^a-z0-9]+", " ", s.lower()).strip()


def load_checklist(path: Path):
    """Carrega o arquivo de configuração do checklist."""
    with path.open() as f:
        data = yaml.safe_load(f)
    return data


def load_schema(schema_path: Path):
    """Carrega o schema JSON para validação."""
    with schema_path.open() as f:
        return json.load(f)


def parse_pr_body(event_path: str):
    """Extrai o corpo do Pull Request a partir do evento do GitHub."""
    if not event_path or not os.path.exists(event_path):
        return ""
    with open(event_path) as f:
        ev = json.load(f)
    pr = ev.get("pull_request") or ev.get("pull_request_target")
    if not pr:
        return ""
    return pr.get("body") or ""


def extract_checked_items(pr_body: str):
    """Extrai os itens marcados como checados no corpo do PR."""
    checked = set()
    if not pr_body:
        return checked
    for line in pr_body.splitlines():
        m = re.match(r"\s*[-*]\s*\[(x|X)\]\s*(.+)", line)
        if m:
            label = normalize(m.group(2))
            checked.add(label)
    return checked


def get_event_labels(event_path: str):
    """Obtém as labels do Pull Request a partir do evento."""
    if not event_path or not os.path.exists(event_path):
        return []
    with open(event_path) as f:
        ev = json.load(f)
    pr = ev.get("pull_request")
    if not pr:
        return []
    labels = pr.get("labels", [])
    return [l.get("name", "") for l in labels]


def main():
    """Função principal do validador de checklist."""
    p = argparse.ArgumentParser(description="Validador de checklist para Pull Requests")
    p.add_argument("--path", required=True, help="Caminho para o arquivo YAML do checklist")
    p.add_argument("--schema", default=".checklist.schema.json", help="Caminho para o schema")
    p.add_argument("--require-label", default=None, help="Exigir uma label específica no PR (modo corporativo)")
    args = p.parse_args()

    checklist_path = Path(args.path)
    if not checklist_path.exists():
        print(f"Arquivo de checklist não encontrado: {checklist_path}")
        sys.exit(1)

    try:
        checklist = load_checklist(checklist_path)
    except Exception as e:
        print(f"Falha ao carregar checklist: {e}")
        sys.exit(1)

    schema_path = Path(args.schema)
    if schema_path.exists():
        try:
            schema = load_schema(schema_path)
            validate(instance=checklist, schema=schema)
        except ValidationError as ve:
            print(f"Validação do schema do checklist falhou: {ve}")
            sys.exit(2)
        except Exception as e:
            print(f"Falha ao validar schema: {e}")
            sys.exit(2)

    event_path = os.environ.get("GITHUB_EVENT_PATH", "")
    pr_body = parse_pr_body(event_path)
    checked = extract_checked_items(pr_body)

    missing = []
    for item in checklist.get("items", []):
        label = item.get("label")
        required = bool(item.get("required", False))
        if not label:
            continue
        if required:
            if normalize(label) not in checked:
                missing.append(label)

    if args.require_label:
        labels = get_event_labels(event_path)
        if args.require_label not in labels:
            print(f"Label obrigatória ausente no PR: {args.require_label}")
            sys.exit(3)

    if missing:
        print("Validação do checklist falhou. Itens obrigatórios não marcados:")
        for m in missing:
            print(f"- {m}")
        sys.exit(4)

    print("Validação do checklist concluída com sucesso.")


if __name__ == '__main__':
    main()
