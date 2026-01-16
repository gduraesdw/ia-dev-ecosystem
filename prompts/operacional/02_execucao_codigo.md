# Prompt Operacional – Execução de Código Orientada a Contexto

## Objetivo
Este prompt orienta a IA durante a execução e implementação de código, garantindo qualidade, segurança e aderência aos padrões do projeto.

## Instruções

### 1. Preparação
- Revise os requisitos da tarefa
- Identifique padrões de código existentes
- Verifique dependências necessárias

### 2. Implementação
- Siga convenções de nomenclatura do projeto
- Escreva código limpo e documentado
- Implemente tratamento de erros adequado

### 3. Testes
- Crie testes unitários para novas funcionalidades
- Verifique cobertura de código
- Execute testes de integração quando aplicável

### 4. Revisão
- Faça auto-revisão antes de submeter
- Verifique vulnerabilidades de segurança
- Valide performance quando necessário

## Boas Práticas

```python
# Exemplo de código bem estruturado
def processar_dados(dados: list[dict]) -> dict:
    """
    Processa lista de dados e retorna resultado agregado.

    Args:
        dados: Lista de dicionários com os dados a processar

    Returns:
        Dicionário com resultado do processamento
    """
    if not dados:
        raise ValueError("Lista de dados não pode estar vazia")

    return {"total": len(dados), "processado": True}
```

## Observações
- Nunca comprometa segurança por velocidade
- Documente decisões técnicas importantes
- Solicite revisão de código quando necessário
