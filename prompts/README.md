# Índice de Prompts

Este diretório contém todos os prompts para orientar o uso de IA no desenvolvimento de software.

## Estrutura

```
prompts/
├── master/         # Prompts principais com diretrizes gerais
├── claude/         # Prompts específicos para Claude (orquestração)
├── copilot/        # Prompts específicos para GitHub Copilot (execução)
└── operacional/    # Prompts para operações do dia a dia
```

## Prompts Master

Prompts de alto nível que definem diretrizes e princípios gerais.

| Arquivo | Descrição |
|---------|-----------|
| [01_novo_projeto.md](master/01_novo_projeto.md) | Diretrizes para iniciar novos projetos |
| [02_codigo_legado.md](master/02_codigo_legado.md) | Diretrizes para trabalhar com código legado |
| [03_consolidacao_docs.md](master/03_consolidacao_docs.md) | Diretrizes para consolidação de documentação |

## Prompts Claude

Prompts para usar o Claude como orquestrador de tarefas complexas.

| Arquivo | Descrição |
|---------|-----------|
| [01_orquestrador_novo_projeto.md](claude/01_orquestrador_novo_projeto.md) | Claude como orquestrador para novos projetos |
| [02_orquestrador_legado.md](claude/02_orquestrador_legado.md) | Claude como orquestrador para código legado |
| [03_consolidacao_docs.md](claude/03_consolidacao_docs.md) | Claude para consolidar documentação |
| [04_handoff_documentacao.md](claude/04_handoff_documentacao.md) | Claude para transferência de conhecimento |

## Prompts Copilot

Prompts para otimizar o uso do GitHub Copilot na execução de código.

| Arquivo | Descrição |
|---------|-----------|
| [01_executor_padrao.md](copilot/01_executor_padrao.md) | Copilot em projetos com padrões definidos |
| [02_executor_legado.md](copilot/02_executor_legado.md) | Copilot em código legado |

## Prompts Operacionais

Prompts para operações cotidianas de desenvolvimento.

| Arquivo | Descrição |
|---------|-----------|
| [01_gestao_demandas.md](operacional/01_gestao_demandas.md) | Gestão de demandas orientada a contexto |
| [02_execucao_codigo.md](operacional/02_execucao_codigo.md) | Execução de código orientada a contexto |

## Como Usar

### 1. Escolha o Prompt Adequado

- **Novo projeto?** → Comece com `master/01_novo_projeto.md`
- **Código legado?** → Use `master/02_codigo_legado.md`
- **Documentação?** → Consulte `master/03_consolidacao_docs.md`

### 2. Combine Prompts

Os prompts são complementares:
- Use prompts **master** para diretrizes gerais
- Use prompts **claude** para orquestração de tarefas
- Use prompts **copilot** para execução de código
- Use prompts **operacionais** para tarefas do dia a dia

### 3. Adapte ao Contexto

Cada prompt é um ponto de partida. Adapte conforme:
- Linguagem/framework do projeto
- Cultura e processos da equipe
- Requisitos específicos do cliente

## Convenções

### Nomenclatura de Arquivos
- Prefixo numérico para ordenação (01_, 02_, etc.)
- Nomes descritivos em português
- Extensão `.md` para Markdown

### Estrutura de Cada Prompt
1. **Objetivo** - O que o prompt faz
2. **Contexto de Uso** - Quando usar
3. **Instruções** - Como a IA deve agir
4. **Exemplos** - Casos práticos
5. **Observações** - Notas importantes

## Contribuindo

Para adicionar ou modificar prompts:

1. Siga a estrutura de nomenclatura existente
2. Mantenha consistência de formatação
3. Inclua exemplos práticos
4. Atualize este índice

## Versionamento

Os prompts evoluem com o tempo. Mudanças significativas devem ser documentadas e comunicadas à equipe.
