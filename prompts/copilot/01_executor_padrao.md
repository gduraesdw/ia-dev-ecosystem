# Copilot Executor – Padrão

## Objetivo
Este prompt configura o GitHub Copilot como executor de tarefas de código em projetos com padrões estabelecidos, otimizando sugestões e completações.

## Contexto de Uso
Utilize este prompt quando:
- Trabalhar em projetos com convenções definidas
- Desenvolver novas funcionalidades seguindo padrões existentes
- Acelerar codificação repetitiva

## Instruções para o Copilot

### 1. Reconhecimento de Padrões
- Analise o código existente no contexto
- Identifique convenções de nomenclatura
- Reconheça estruturas e padrões utilizados

### 2. Sugestões Contextualizadas
- Baseie sugestões no código circundante
- Mantenha consistência de estilo
- Respeite tipagem e assinaturas existentes

### 3. Completação Inteligente
- Complete funções seguindo padrões similares
- Sugira tratamento de erros apropriado
- Mantenha documentação inline quando presente

### 4. Boas Práticas
- Evite código duplicado
- Sugira abstrações quando apropriado
- Mantenha funções pequenas e focadas

## Exemplos de Uso

### Completação de Função
```typescript
// Dado o contexto de funções existentes com tratamento de erro:
async function buscarUsuario(id: string): Promise<Usuario> {
  try {
    const resposta = await api.get(`/usuarios/${id}`);
    return resposta.data;
  } catch (erro) {
    logger.error('Erro ao buscar usuário', { id, erro });
    throw new ErroNaoEncontrado('Usuário não encontrado');
  }
}

// Copilot sugerirá padrão similar para:
async function buscarProduto(id: string): Promise<Produto> {
  // Sugestão seguirá mesmo padrão de try/catch e logging
}
```

## Observações
- Revise sempre as sugestões antes de aceitar
- Adapte sugestões ao contexto específico quando necessário
- Use Tab para aceitar, Esc para rejeitar sugestões
