# Modelo de Ação para Checklist

## Como usar este modelo:

- O projeto inclui uma configuração de checklist em `.github/checklist.yaml`.
- Ao abrir um PR, inclua a seção de checklist (veja `.github/PULL_REQUEST_TEMPLATE.md`).
- O workflow `.github/workflows/checklist.yml` validará se os itens obrigatórios estão marcados no corpo do PR.
- Para uso corporativo/regulatório, utilize o workflow `.github/workflows/checklist-corp.yml` que requer a label `compliance-approved` no PR.

Personalize `.github/checklist.yaml` para adicionar ou remover itens.
