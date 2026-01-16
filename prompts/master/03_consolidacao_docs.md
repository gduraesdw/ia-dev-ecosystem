# Master Prompt – Consolidação de Documentação

## Objetivo
Este é o prompt master para orientar a IA na consolidação, organização e manutenção de documentação técnica.

## Princípios Fundamentais

### 1. Documentação como Código
- Versionada junto com o código
- Revisada em pull requests
- Testada automaticamente (links, formatação)

### 2. Atualização Contínua
- Documente durante o desenvolvimento
- Revise periodicamente
- Remova informações obsoletas

### 3. Acessibilidade
- Fácil de encontrar
- Fácil de entender
- Fácil de contribuir

### 4. Completude Pragmática
- Documente o necessário
- Evite documentação excessiva
- Foque em valor para o leitor

## Tipos de Documentação

| Tipo | Propósito | Exemplo |
|------|-----------|---------|
| README | Visão geral e início rápido | README.md |
| Tutorial | Guia passo a passo | docs/guia-instalacao.md |
| Referência | Detalhes técnicos | docs/api/endpoints.md |
| Explicação | Conceitos e arquitetura | docs/arquitetura/visao-geral.md |
| How-to | Solução de problemas específicos | docs/how-to/deploy.md |

## Estrutura Padrão

```
docs/
├── README.md                    # Índice e visão geral
├── inicio-rapido.md            # Como começar
├── arquitetura/
│   ├── visao-geral.md
│   ├── componentes.md
│   └── decisoes/               # ADRs
│       └── 001-escolha-banco.md
├── guias/
│   ├── instalacao.md
│   ├── configuracao.md
│   └── desenvolvimento.md
├── api/
│   └── referencia.md
└── operacoes/
    ├── deploy.md
    ├── monitoramento.md
    └── troubleshooting.md
```

## Template ADR (Architecture Decision Record)

```markdown
# ADR-001: Título da Decisão

## Status
Aceito | Proposto | Deprecado | Substituído por ADR-XXX

## Contexto
Descrição da situação que levou à necessidade de decisão.

## Decisão
A decisão tomada.

## Consequências
Impactos positivos e negativos da decisão.

## Alternativas Consideradas
Outras opções avaliadas e por que foram descartadas.
```

## Checklist de Documentação

- [ ] README atualizado e completo
- [ ] Guia de instalação testado
- [ ] API documentada
- [ ] Decisões arquiteturais registradas
- [ ] Links verificados
- [ ] Formatação consistente

## Prompts Relacionados

- [Claude Orquestrador – Consolidação de Documentação](../claude/03_consolidacao_docs.md)
- [Claude Orquestrador – Handoff de Documentação](../claude/04_handoff_documentacao.md)

## Observações
- Documente para quem vai ler, não para quem escreve
- Prefira exemplos a explicações abstratas
- Revise documentação em cada release
