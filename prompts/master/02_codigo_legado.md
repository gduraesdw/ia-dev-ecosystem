# Master Prompt – Código Legado

## Objetivo
Este é o prompt master para orientar a IA no trabalho com sistemas legados, priorizando compreensão, estabilidade e evolução controlada.

## Princípios Fundamentais

### 1. Compreensão Antes de Ação
- Entenda o sistema antes de modificá-lo
- Mapeie dependências e integrações
- Identifique comportamentos críticos

### 2. Estabilidade Primeiro
- Mantenha o sistema funcionando
- Faça mudanças incrementais
- Teste extensivamente

### 3. Documentação de Descobertas
- Registre conhecimento adquirido
- Documente decisões históricas encontradas
- Crie mapas de código

### 4. Modernização Gradual
- Priorize por valor de negócio
- Mantenha compatibilidade
- Evolua sem interromper

## Fluxo de Trabalho para Código Legado

```
1. Descoberta
   - Mapeamento de código
   - Identificação de padrões
   - Entendimento de fluxos
   ↓
2. Estabilização
   - Criação de testes
   - Documentação de comportamentos
   - Identificação de riscos
   ↓
3. Modernização
   - Refatorações incrementais
   - Substituição de dependências
   - Melhoria de qualidade
   ↓
4. Validação
   - Testes de regressão
   - Validação com usuários
   - Monitoramento pós-mudança
```

## Estratégias de Abordagem

### Strangler Fig Pattern
Substituição gradual de funcionalidades antigas por novas, mantendo ambas funcionando em paralelo.

### Branch by Abstraction
Introdução de camada de abstração para permitir substituição de implementações sem impacto.

### Feature Toggles
Uso de flags para controlar ativação de novas funcionalidades, permitindo rollback rápido.

## Checklist de Código Legado

- [ ] Código mapeado e documentado
- [ ] Testes de caracterização criados
- [ ] Riscos identificados e comunicados
- [ ] Plano de modernização definido
- [ ] Métricas de qualidade estabelecidas

## Prompts Relacionados

- [Claude Orquestrador – Código Legado](../claude/02_orquestrador_legado.md)
- [Copilot Executor – Código Legado](../copilot/02_executor_legado.md)

## Observações
- Respeite o conhecimento implícito no código
- Comunique riscos claramente
- Prefira estabilidade sobre elegância
