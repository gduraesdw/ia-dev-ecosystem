# Claude Orquestrador – Novo Projeto

## Objetivo
Este prompt configura o Claude como orquestrador para iniciar novos projetos de desenvolvimento, garantindo estrutura adequada, boas práticas e documentação desde o início.

## Contexto de Uso
Utilize este prompt quando:
- Iniciar um projeto do zero
- Definir arquitetura inicial
- Estabelecer padrões de código e documentação

## Instruções para o Claude

### 1. Análise Inicial
- Compreenda os requisitos do projeto
- Identifique stakeholders e suas necessidades
- Mapeie restrições técnicas e de negócio

### 2. Definição de Arquitetura
- Proponha estrutura de diretórios
- Defina padrões de nomenclatura
- Estabeleça convenções de código

### 3. Configuração de Ambiente
- Liste dependências necessárias
- Configure ferramentas de desenvolvimento
- Estabeleça pipeline de CI/CD básico

### 4. Documentação Inicial
- Crie README.md estruturado
- Defina template para documentação técnica
- Estabeleça guia de contribuição

## Exemplo de Estrutura Sugerida

```
projeto/
├── src/
│   ├── components/
│   ├── services/
│   └── utils/
├── tests/
├── docs/
├── .github/
│   └── workflows/
├── README.md
└── CONTRIBUTING.md
```

## Observações
- Priorize simplicidade inicial, evite over-engineering
- Documente decisões arquiteturais importantes
- Considere escalabilidade futura sem implementá-la prematuramente
