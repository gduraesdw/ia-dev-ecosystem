# Checklist GitHub Action Template

This repository provides a reusable GitHub Actions-based checklist validator and related tooling.

Quick start

1. Add secrets:
   - `REPO_TEMPLATE_TOKEN` — personal token with permission to update repository settings (used by `make-template` workflow).

2. Install dependencies locally:
```bash
python -m pip install -r requirements.txt
```

3. Run validator locally:
```bash
python scripts/checklist.py --path .github/checklist.yaml
```

4. Run docs validation locally:
```bash
python scripts/validate_docs.py
```

Workflows included

- `.github/workflows/checklist.yml` — validates PR checklist presence.
- `.github/workflows/checklist-comment.yml` — validates checklist and posts a comment to the PR.
- `.github/workflows/checklist-corp.yml` — corporate workflow requiring `compliance-approved` label.
- `.github/workflows/corp-extended.yml` — runs extra corporate checks (e.g., presence of `scans/security-scan-report.md`).
- `.github/workflows/make-template.yml` — manual workflow to mark a repository as template (requires `REPO_TEMPLATE_TOKEN` secret).
- `.github/workflows/tests.yml` — runs unit tests with `pytest` (added by this template).

Security

- Never paste tokens or secrets into chat or code. Use GitHub Secrets or the `gh` CLI to set repository secrets.
- The repository workflows assume the default `GITHUB_TOKEN` for commenting and other permitted operations.

Customization

- Edit `.github/checklist.yaml` to change checklist items.
- Extend `scripts/corp_checks.py` to add organization-specific controls.

Support

If you want I can also open a PR that demonstrates the full flow or add more automated scanners to the corporate profile.
# IA-Oriented Development Ecosystem

Este repositório define um **ecossistema completo de desenvolvimento de software orientado por IA**,
estruturando governança, documentação, execução e evolução contínua.

## Visão Geral

Este repositório NÃO é sobre código de produto.
Ele é sobre **como construir software com IA de forma madura, rastreável e escalável**.

## Princípios
- Documentação como fonte da verdade (/docs)
- Separação clara de papéis (Claude x Copilot)
- IA como parte do processo, não atalho
- Docker como ambiente canônico
- Decisões explícitas e versionadas

## Estrutura

```
/prompts
  /master
  /operational
  /claude
  /copilot
/docs (gerado nos projetos)
```

## Como usar

### Novo projeto
1. Use prompts/master/01_master_prompt_new_project.md
2. Inicie Claude com prompts/claude/04_claude_orchestrator_new_project.md
3. Use Copilot com prompts/copilot/07_copilot_executor_standard.md

### Código legado
1. Use prompts/master/02_master_prompt_legacy_code.md
2. Claude com prompts/claude/05_claude_orchestrator_legacy.md
3. Copilot com prompts/copilot/08_copilot_executor_legacy.md

### Operação diária
- Demandas: prompts/operational/11_operational_demand_management.md
- Execução: prompts/operational/12_operational_code_execution.md

## Resultado esperado
- Times mais previsíveis
- Menos retrabalho
- Contexto explícito
- IA trabalhando com segurança
