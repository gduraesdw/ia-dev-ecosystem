#!/usr/bin/env python3
"""
Verificações Corporativas Adicionais.

Este script executa verificações extras para ambientes corporativos/regulados,
incluindo validação de labels e presença de relatórios de segurança.
"""
import os
import json
import sys
from pathlib import Path


def load_event(path: str):
    """Carrega o evento do GitHub a partir do arquivo JSON."""
    if not path or not os.path.exists(path):
        return {}
    with open(path, 'r') as f:
        return json.load(f)


def main():
    """Função principal das verificações corporativas."""
    event_path = os.environ.get('GITHUB_EVENT_PATH', '')
    event = load_event(event_path)
    pr = event.get('pull_request') or {}
    labels = [l.get('name', '') for l in pr.get('labels', [])]

    required_label = 'compliance-approved'
    if required_label not in labels:
        print(f'Label obrigatória ausente: {required_label}')
        sys.exit(2)

    # Verificação adicional: garantir que o relatório de segurança existe
    scan_report = Path('scans/security-scan-report.md')
    if not scan_report.exists():
        print('Relatório de escaneamento de segurança ausente: scans/security-scan-report.md')
        sys.exit(3)

    print('Verificações corporativas concluídas com sucesso')


if __name__ == '__main__':
    main()
