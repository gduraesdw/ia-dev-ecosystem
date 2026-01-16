#!/usr/bin/env python3
"""
Validador de Documentação.

Este script valida arquivos YAML e Markdown no repositório,
verificando sintaxe e conteúdo básico.
"""
import sys
from pathlib import Path
import yaml


def validate_yaml(path: Path) -> bool:
    """Valida sintaxe de um arquivo YAML."""
    try:
        with path.open() as f:
            yaml.safe_load(f)
        return True
    except Exception as e:
        print(f"Erro de parse YAML em {path}: {e}")
        return False


def validate_markdown(path: Path) -> bool:
    """Valida se um arquivo Markdown não está vazio."""
    try:
        text = path.read_text(encoding='utf-8')
        if len(text.strip()) == 0:
            print(f"Arquivo Markdown vazio: {path}")
            return False
        return True
    except Exception as e:
        print(f"Erro ao ler Markdown {path}: {e}")
        return False


def main():
    """Função principal que valida todos os arquivos de documentação."""
    repo = Path('.')
    ok = True

    # Validar arquivos YAML
    for p in repo.rglob('*.yml'):
        ok = validate_yaml(p) and ok
    for p in repo.rglob('*.yaml'):
        ok = validate_yaml(p) and ok

    # Validar arquivos Markdown
    for p in repo.rglob('*.md'):
        ok = validate_markdown(p) and ok

    if not ok:
        print('Validação de documentação falhou')
        sys.exit(1)
    print('Validação de documentação concluída com sucesso')


if __name__ == '__main__':
    main()
