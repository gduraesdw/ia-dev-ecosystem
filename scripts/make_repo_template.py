#!/usr/bin/env python3
"""
Marcar repositório GitHub como Template.

Uso:
  export GITHUB_TOKEN=ghp_...
  python scripts/make_repo_template.py --owner minha_org --repo meu_repo

Este script requer um token de acesso pessoal com escopo `repo`
(ou permissões apropriadas da organização).
"""
import argparse
import os
import sys
import requests


def make_template(owner: str, repo: str, token: str) -> int:
    """Marca um repositório como template via API do GitHub."""
    url = f"https://api.github.com/repos/{owner}/{repo}"
    headers = {
        "Authorization": f"token {token}",
        "Accept": "application/vnd.github.v3+json",
    }
    payload = {"is_template": True}
    r = requests.patch(url, json=payload, headers=headers)
    if r.status_code in (200, 201):
        print(f"Repositório {owner}/{repo} marcado como template.")
        return 0
    else:
        print(f"Falha ao marcar como template: {r.status_code} {r.text}")
        return 2


def main():
    """Função principal para marcar repositório como template."""
    p = argparse.ArgumentParser(description="Marca um repositório GitHub como Template")
    p.add_argument("--owner", required=True, help="Proprietário do repositório (usuário ou organização)")
    p.add_argument("--repo", required=True, help="Nome do repositório")
    args = p.parse_args()

    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN") or os.environ.get("REPO_TOKEN")
    if not token:
        print("Variável de ambiente GITHUB_TOKEN, GH_TOKEN ou REPO_TOKEN é obrigatória.")
        sys.exit(1)

    sys.exit(make_template(args.owner, args.repo, token))


if __name__ == '__main__':
    main()
