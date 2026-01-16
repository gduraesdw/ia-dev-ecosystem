# Modelo de Ação GitHub para Checklist

Este repositório fornece um validador de checklist reutilizável baseado em GitHub Actions e ferramentas relacionadas.

## Início Rápido

1. Adicione os secrets necessários:
   - `REPO_TEMPLATE_TOKEN` — token pessoal com permissão para atualizar configurações do repositório (usado pelo workflow `make-template`).

2. Instale as dependências localmente:
```bash
python -m pip install -r requirements.txt
```

3. Execute o validador localmente:
```bash
python scripts/checklist.py --path .github/checklist.yaml
```

4. Execute a validação de documentação localmente:
```bash
python scripts/validate_docs.py
```

## Workflows Incluídos

- `.github/workflows/checklist.yml` — valida a presença do checklist no PR.
- `.github/workflows/checklist-comment.yml` — valida o checklist e posta um comentário no PR.
- `.github/workflows/checklist-corp.yml` — workflow corporativo que requer a label `compliance-approved`.
- `.github/workflows/corp-extended.yml` — executa verificações corporativas extras (ex: presença de `scans/security-scan-report.md`).
- `.github/workflows/make-template.yml` — workflow manual para marcar um repositório como template (requer o secret `REPO_TEMPLATE_TOKEN`).
- `.github/workflows/tests.yml` — executa testes unitários com `pytest` (adicionado por este template).

## Segurança

- Nunca cole tokens ou secrets em chat ou código. Use GitHub Secrets ou a CLI `gh` para configurar secrets do repositório.
- Os workflows do repositório assumem o uso do `GITHUB_TOKEN` padrão para comentários e outras operações permitidas.

## Personalização

- Edite `.github/checklist.yaml` para alterar os itens do checklist.
- Estenda `scripts/corp_checks.py` para adicionar controles específicos da organização.

## Suporte

Se desejar, também posso abrir um PR que demonstra o fluxo completo ou adicionar mais scanners automatizados ao perfil corporativo.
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
