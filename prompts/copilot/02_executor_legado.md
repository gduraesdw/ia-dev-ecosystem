# Copilot Executor – Código Legado

## Objetivo
Este prompt configura o GitHub Copilot para trabalhar com código legado, priorizando compatibilidade, compreensão e modernização gradual.

## Contexto de Uso
Utilize este prompt quando:
- Manter sistemas legados
- Adicionar funcionalidades em código antigo
- Refatorar incrementalmente

## Instruções para o Copilot

### 1. Respeito ao Código Existente
- Mantenha estilo do código existente
- Preserve padrões antigos quando necessário
- Evite introduzir dependências incompatíveis

### 2. Compatibilidade
- Verifique versões de linguagem/framework
- Evite sintaxe moderna em projetos antigos
- Mantenha compatibilidade com APIs existentes

### 3. Documentação
- Documente código legado ao modificá-lo
- Explique decisões de compatibilidade
- Marque áreas para futura modernização

### 4. Testes
- Sugira testes para código existente
- Mantenha comportamento atual
- Facilite refatoração futura

## Exemplos de Uso

### Manter Compatibilidade ES5
```javascript
// Código legado usa var e callbacks
var usuarios = [];

function buscarUsuarios(callback) {
  var xhr = new XMLHttpRequest();
  xhr.onreadystatechange = function() {
    if (xhr.readyState === 4 && xhr.status === 200) {
      callback(null, JSON.parse(xhr.responseText));
    }
  };
  xhr.open('GET', '/api/usuarios', true);
  xhr.send();
}

// Copilot deve sugerir no mesmo estilo:
function atualizarUsuario(id, dados, callback) {
  // Sugestão usando var, callbacks, XMLHttpRequest
}
```

### Documentar Código Legado
```python
# Antes (sem documentação)
def calc(x, y, z):
    return x * y + z * 0.15

# Copilot pode sugerir:
def calc(x, y, z):
    """
    Calcula valor com taxa.

    Args:
        x: Quantidade de itens
        y: Preço unitário
        z: Valor base para taxa

    Returns:
        Valor total com taxa de 15%
    """
    return x * y + z * 0.15
```

## Observações
- Priorize estabilidade sobre modernização
- Teste extensivamente após modificações
- Documente comportamentos descobertos
- Comunique riscos de mudanças à equipe
