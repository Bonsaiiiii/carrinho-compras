# Sistema de Carrinho de Compras

Um sistema completo de carrinho de compras para e-commerce, implementado em Python seguindo o desafio KATA progressivo.

## Descrição

Este projeto implementa um sistema de carrinho de compras que evolui em 4 fases:
- **Fase 1**: Estrutura básica (adicionar, listar, calcular total)
- **Fase 2**: Melhorias (remover, controlar quantidade, validações)
- **Fase 3**: Sistema de descontos (desconto automático, frete grátis, cupons)
- **Fase 4**: Recursos avançados (histórico, categorias, estatísticas, interface)

## Funcionalidades

### Funcionalidades Básicas
- Adicionar produtos ao carrinho
- Listar produtos com detalhes
- Calcular total com impostos e descontos
- Remover produtos
- Alterar quantidades

### Funcionalidades Avançadas
- **Sistema de Descontos**:
  - 10% de desconto automático para compras > R$1000
  - Frete grátis para compras ≥ R$500
  - Cupons: BLACKFRIDAY (20%), PRIMEIRACOMPRA (15%), FIDELIDADE (10%)

- **Organização**:
  - Produtos categorizados (Roupas, Eletrônicos, Calçados, etc.)
  - Filtros por categoria
  - Histórico completo de operações

- **Análise**:
  - Estatísticas detalhadas do carrinho
  - Resumo financeiro completo
  - Produtos mais caros/baratos

- **Interface**:
  - Menu interativo completo
  - Validações robustas
  - Feedback visual com emojis

## Instalação e Execução

### Pré-requisitos
- Python 3.7 ou superior

### Passos para executar

1. **Clone o repositório**:
```bash
git clone https://github.com/Bonsaiiiii/carrinho-compras.git
cd carrinho-compras
```

2. **Execute o programa**:
```bash
python carrinho.py
```

3. **Escolha o modo de execução**:
   - **Opção 1**: Menu interativo (recomendado)
   - **Opção 2**: Teste automático (demonstração)

## Exemplos de Uso

### Fase 1 - Uso Básico
```python
# Criar produtos
produto1 = Produto("Camiseta", 39.90)
produto2 = Produto("Calça Jeans", 99.90)

# Criar carrinho e adicionar produtos
carrinho = CarrinhoCompras()
carrinho.adicionarProduto(produto1)
carrinho.adicionarProduto(produto2)

# Listar produtos e calcular total
carrinho.listarProdutos()
total = carrinho.calcularTotal()
print(f"Total: R${total:.2f}")
```

### Fase 2 - Controle de Quantidade
```python
# Alterar quantidade
carrinho.alterarQuantidade("Camiseta", 3)

# Remover produto
carrinho.removerProduto("Calça Jeans")

# Verificar resultado
carrinho.listarProdutos()
```

### Fase 3 - Sistema de Descontos
```python
# Adicionar produtos para atingir desconto
produto3 = Produto("Smartphone", 799.90)
carrinho.adicionarProduto(produto3)

# Aplicar cupom
carrinho.aplicarCupom("BLACKFRIDAY")

# Calcular com descontos e frete
total = carrinho.calcularTotal()
# Saída: Desconto automático + cupom + frete grátis aplicados
```

## Menu Interativo

O sistema inclui um menu completo com as seguintes opções:

1. Ver produtos disponíveis
2. Adicionar produto ao carrinho
3. Listar produtos no carrinho
4. Alterar quantidade de produto
5. Remover produto do carrinho
6. Aplicar cupom de desconto
7. Remover cupom
8. Ver produtos por categoria
9. Calcular total
10. Ver histórico de operações
11. Ver estatísticas do carrinho
12. Limpar carrinho
13. Sair

## Executar Testes

Para executar o teste automático que demonstra todas as funcionalidades:

```bash
python carrinho_compras.py
# Escolha opção 2 - Teste automático
```

## Arquitetura

### Classes Principais

- **`Produto`**: Representa um item com nome, preço e categoria
- **`CarrinhoCompras`**: Gerencia todos os produtos e operações do carrinho

### Métodos Principais

```python
# Métodos básicos
adicionarProduto(produto)
removerProduto(nome)
listarProdutos()
calcularTotal()

# Métodos avançados
alterarQuantidade(nome, nova_quantidade)
aplicarCupom(cupom)
mostrarHistorico()
obterEstatisticas()
listarPorCategoria(categoria)
```

## Cupons Disponíveis

| Cupom | Desconto | Descrição |
|-------|----------|-----------|
| BLACKFRIDAY | 20% | Promoção Black Friday |
| PRIMEIRACOMPRA | 15% | Desconto primeira compra |
| FIDELIDADE | 10% | Programa fidelidade |

## Regras de Desconto

- **Desconto Automático**: 10% para compras acima de R$1.000
- **Frete Grátis**: Compras acima de R$500
- **Frete Pago**: R$30,00 para compras abaixo de R$500

## Estrutura do Projeto

```
carrinho-compras/
├── carrinho.py    # Código principal
├── README.md             # Este arquivo
```

