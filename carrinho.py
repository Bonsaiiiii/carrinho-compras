class Produto:
    """Classe que representa um produto no sistema."""
    
    def __init__(self, nome, preco, categoria="Geral"):
        self.nome = nome
        self.preco = preco
        self.categoria = categoria
        self.quantidade = 1

    def __repr__(self):
        return f'{self.nome} (R${self.preco:.2f}) x{self.quantidade} - Categoria: {self.categoria}'


class CarrinhoCompras:
    """Sistema completo de carrinho de compras com todas as funcionalidades."""
    
    def __init__(self):
        self.produtos = {}
        self.cupom = None
        self.historico = []
        self.cupons_validos = {
            "BLACKFRIDAY": 0.2,  # 20% de desconto
            "PRIMEIRACOMPRA": 0.15,  # 15% de desconto
            "FIDELIDADE": 0.1,  # 10% de desconto
        }

    def adicionarProduto(self, produto):
        """Adiciona um produto ao carrinho ou aumenta sua quantidade."""
        if produto.nome in self.produtos:
            self.produtos[produto.nome].quantidade += 1
            self.historico.append(f'Quantidade aumentada: {produto.nome} (Total: {self.produtos[produto.nome].quantidade})')
        else:
            self.produtos[produto.nome] = produto
            self.historico.append(f'Adicionado: {produto.nome}')
        print(f"{produto.nome} adicionado ao carrinho!")

    def removerProduto(self, nome):
        """Remove completamente um produto do carrinho."""
        if nome in self.produtos:
            produto_removido = self.produtos[nome]
            del self.produtos[nome]
            self.historico.append(f'Removido: {nome}')
            print(f"{nome} removido do carrinho!")
        else:
            print("Produto não encontrado no carrinho.")

    def alterarQuantidade(self, nome, nova_quantidade):
        """Altera a quantidade de um produto específico."""
        if nome in self.produtos:
            quantidade_anterior = self.produtos[nome].quantidade
            self.produtos[nome].quantidade = nova_quantidade
            self.historico.append(f'Quantidade alterada: {nome} de {quantidade_anterior} para {nova_quantidade}')
            print(f"Quantidade de {nome} alterada para {nova_quantidade}")
        else:
            print("Produto não encontrado no carrinho.")

    def aplicarCupom(self, cupom):
        """Aplica um cupom de desconto válido."""
        cupom_upper = cupom.upper()
        if cupom_upper in self.cupons_validos:
            self.cupom = cupom_upper
            desconto = self.cupons_validos[cupom_upper] * 100
            self.historico.append(f'Cupom aplicado: {cupom_upper} ({desconto}% de desconto)')
            print(f"Cupom {cupom_upper} aplicado! Desconto de {desconto}%")
        else:
            print("Cupom inválido!")

    def removerCupom(self):
        """Remove o cupom aplicado."""
        if self.cupom:
            cupom_removido = self.cupom
            self.cupom = None
            self.historico.append(f'Cupom removido: {cupom_removido}')
            print(f"Cupom {cupom_removido} removido!")
        else:
            print("Nenhum cupom aplicado para remover.")

    def listarProdutos(self):
        """Lista todos os produtos no carrinho."""
        if not self.produtos:
            print("Carrinho vazio!")
            return
        
        print("\nPRODUTOS NO CARRINHO:")
        print("-" * 50)
        for produto in self.produtos.values():
            total_produto = produto.preco * produto.quantidade
            print(f"{produto.nome}")
            print(f"  Preço unitário: R${produto.preco:.2f}")
            print(f"  Quantidade: {produto.quantidade}")
            print(f"  Categoria: {produto.categoria}")
            print(f"  Subtotal: R${total_produto:.2f}")
            print("-" * 30)

    def listarPorCategoria(self, categoria):
        """Lista produtos de uma categoria específica."""
        produtos_categoria = [p for p in self.produtos.values() if p.categoria.lower() == categoria.lower()]
        
        if not produtos_categoria:
            print(f"Nenhum produto da categoria '{categoria}' encontrado no carrinho.")
            return
        
        print(f"\nPRODUTOS DA CATEGORIA '{categoria.upper()}':")
        print("-" * 50)
        for produto in produtos_categoria:
            total_produto = produto.preco * produto.quantidade
            print(f"{produto.nome} - R${produto.preco:.2f} x{produto.quantidade} = R${total_produto:.2f}")

    def calcularSubtotal(self):
        """Calcula o subtotal antes de descontos e frete."""
        return sum(produto.preco * produto.quantidade for produto in self.produtos.values())

    def calcularDesconto(self, subtotal):
        """Calcula o desconto total aplicável."""
        desconto_total = 0
        
        # Desconto automático de 10% para compras acima de R$ 1000
        if subtotal > 1000:
            desconto_total += subtotal * 0.1
            print(f"Desconto automático (compras > R$1000): R${subtotal * 0.1:.2f}")
        
        # Desconto do cupom
        if self.cupom and self.cupom in self.cupons_validos:
            desconto_cupom = subtotal * self.cupons_validos[self.cupom]
            desconto_total += desconto_cupom
            print(f"Desconto do cupom {self.cupom}: R${desconto_cupom:.2f}")
        
        return desconto_total

    def calcularFrete(self, valor_com_desconto):
        """Calcula o valor do frete."""
        if valor_com_desconto >= 500:
            print("Frete GRÁTIS (compras ≥ R$500)")
            return 0
        else:
            print("Frete: R$30.00")
            return 30

    def calcularTotal(self):
        """Calcula o total final com todos os descontos e frete."""
        if not self.produtos:
            return 0
        
        subtotal = self.calcularSubtotal()
        
        print(f"\nRESUMO DO PEDIDO:")
        print("-" * 40)
        print(f"  Subtotal: R${subtotal:.2f}")
        
        # Calcular descontos
        desconto_total = self.calcularDesconto(subtotal)
        valor_com_desconto = subtotal - desconto_total
        
        if desconto_total > 0:
            print(f"  Total de descontos: -R${desconto_total:.2f}")
            print(f"  Valor com descontos: R${valor_com_desconto:.2f}")
        
        # Calcular frete
        frete = self.calcularFrete(valor_com_desconto)
        
        total_final = valor_com_desconto + frete
        print("-" * 40)
        print(f"  TOTAL FINAL: R${total_final:.2f}")
        
        return total_final

    def mostrarHistorico(self):
        """Mostra o histórico de todas as operações realizadas."""
        if not self.historico:
            print("Nenhuma operação realizada ainda.")
            return
        
        print("\nHISTÓRICO DE OPERAÇÕES:")
        print("-" * 50)
        for i, acao in enumerate(self.historico, 1):
            print(f"{i:2d}. {acao}")

    def limparCarrinho(self):
        """Limpa todo o carrinho e histórico."""
        self.produtos.clear()
        self.cupom = None
        self.historico.append("Carrinho limpo")
        print("Carrinho limpo com sucesso!")

    def obterEstatisticas(self):
        """Mostra estatísticas do carrinho."""
        if not self.produtos:
            print("Carrinho vazio - sem estatísticas disponíveis.")
            return
        
        total_itens = sum(produto.quantidade for produto in self.produtos.values())
        produto_mais_caro = max(self.produtos.values(), key=lambda p: p.preco)
        produto_mais_barato = min(self.produtos.values(), key=lambda p: p.preco)
        
        # Contar produtos por categoria
        categorias = {}
        for produto in self.produtos.values():
            categorias[produto.categoria] = categorias.get(produto.categoria, 0) + produto.quantidade
        
        print("\nESTATÍSTICAS DO CARRINHO:")
        print("-" * 40)
        print(f"  Total de tipos de produtos: {len(self.produtos)}")
        print(f"  Total de itens: {total_itens}")
        print(f"  Produto mais caro: {produto_mais_caro.nome} (R${produto_mais_caro.preco:.2f})")
        print(f"  Produto mais barato: {produto_mais_barato.nome} (R${produto_mais_barato.preco:.2f})")
        print(f"  Categorias no carrinho:")
        for categoria, quantidade in categorias.items():
            print(f"    • {categoria}: {quantidade} item(s)")


def menu_principal():
    """Interface de menu para interação com o usuário."""
    carrinho = CarrinhoCompras()
    
    # Produtos de exemplo
    produtos_disponiveis = {
        1: Produto("Camiseta Básica", 39.90, "Roupas"),
        2: Produto("Calça Jeans", 99.90, "Roupas"),
        3: Produto("Tênis Esportivo", 189.90, "Calçados"),
        4: Produto("Smartphone", 799.90, "Eletrônicos"),
        5: Produto("Fone Bluetooth", 89.90, "Eletrônicos"),
        6: Produto("Livro Python", 49.90, "Livros"),
        7: Produto("Mochila", 69.90, "Acessórios"),
    }
    
    while True:
        print("\n" + "="*50)
        print("SISTEMA DE CARRINHO DE COMPRAS")
        print("="*50)
        print("1. Ver produtos disponíveis")
        print("2. Adicionar produto ao carrinho")
        print("3. Listar produtos no carrinho")
        print("4. Alterar quantidade de produto")
        print("5. Remover produto do carrinho")
        print("6. Aplicar cupom de desconto")
        print("7. Remover cupom")
        print("8. Ver produtos por categoria")
        print("9. Calcular total")
        print("10. Ver histórico de operações")
        print("11. Ver estatísticas do carrinho")
        print("12. Limpar carrinho")
        print("13. Sair")
        print("-"*50)
        
        try:
            opcao = int(input("Escolha uma opção (1-13): "))
            
            if opcao == 1:
                print("\nPRODUTOS DISPONÍVEIS:")
                print("-" * 50)
                for codigo, produto in produtos_disponiveis.items():
                    print(f"{codigo}. {produto.nome} - R${produto.preco:.2f} ({produto.categoria})")
                    
            elif opcao == 2:
                print("\nPRODUTOS DISPONÍVEIS:")
                for codigo, produto in produtos_disponiveis.items():
                    print(f"{codigo}. {produto.nome} - R${produto.preco:.2f}")
                
                codigo_produto = int(input("\nDigite o código do produto: "))
                if codigo_produto in produtos_disponiveis:
                    produto_escolhido = produtos_disponiveis[codigo_produto]
                    # Criar uma nova instância para não modificar o original
                    novo_produto = Produto(produto_escolhido.nome, produto_escolhido.preco, produto_escolhido.categoria)
                    carrinho.adicionarProduto(novo_produto)
                else:
                    print("Código de produto inválido!")
                    
            elif opcao == 3:
                carrinho.listarProdutos()
                
            elif opcao == 4:
                if not carrinho.produtos:
                    print("Carrinho vazio!")
                    continue
                carrinho.listarProdutos()
                nome_produto = input("\nDigite o nome do produto para alterar quantidade: ")
                nova_quantidade = int(input("Digite a nova quantidade: "))
                if nova_quantidade <= 0:
                    print("Quantidade deve ser maior que zero!")
                    continue
                carrinho.alterarQuantidade(nome_produto, nova_quantidade)
                
            elif opcao == 5:
                if not carrinho.produtos:
                    print("Carrinho vazio!")
                    continue
                carrinho.listarProdutos()
                nome_produto = input("\nDigite o nome do produto para remover: ")
                carrinho.removerProduto(nome_produto)
                
            elif opcao == 6:
                print("\nCUPONS DISPONÍVEIS:")
                for cupom, desconto in carrinho.cupons_validos.items():
                    print(f"  • {cupom}: {int(desconto*100)}% de desconto")
                cupom = input("\nDigite o cupom: ")
                carrinho.aplicarCupom(cupom)
                
            elif opcao == 7:
                carrinho.removerCupom()
                
            elif opcao == 8:
                categoria = input("Digite a categoria para filtrar: ")
                carrinho.listarPorCategoria(categoria)
                
            elif opcao == 9:
                carrinho.calcularTotal()
                
            elif opcao == 10:
                carrinho.mostrarHistorico()
                
            elif opcao == 11:
                carrinho.obterEstatisticas()
                
            elif opcao == 12:
                confirmacao = input("Tem certeza que deseja limpar o carrinho? (s/n): ")
                if confirmacao.lower() == 's':
                    carrinho.limparCarrinho()
                    
            elif opcao == 13:
                print("Obrigado por usar nosso sistema!")
                break
                
            else:
                print("Opção inválida! Escolha entre 1 e 13.")
                
        except ValueError:
            print("Por favor, digite apenas números!")
        except KeyboardInterrupt:
            print("\n\nSistema encerrado pelo usuário!")
            break
        except Exception as e:
            print(f"Erro inesperado: {e}")

        # Pausa para o usuário ver o resultado
        input("\nPressione Enter para continuar...")


# Função para teste automático
def teste_automatico():
    """Executa um teste automático do sistema."""
    print("INICIANDO TESTE AUTOMÁTICO DO SISTEMA")
    print("="*50)
    
    carrinho = CarrinhoCompras()
    
    # Criando produtos de teste
    produto1 = Produto("Camiseta", 39.90, "Roupas")
    produto2 = Produto("Calça Jeans", 99.90, "Roupas")
    produto3 = Produto("Tênis", 189.90, "Calçados")
    produto4 = Produto("Smartphone", 799.90, "Eletrônicos")
    
    print("\n1. Adicionando produtos...")
    carrinho.adicionarProduto(produto1)
    carrinho.adicionarProduto(produto2)
    carrinho.adicionarProduto(produto3)
    carrinho.adicionarProduto(produto4)
    
    print("\n2. Adicionando produto duplicado...")
    carrinho.adicionarProduto(produto1)  # Deve aumentar a quantidade
    
    print("\n3. Listando produtos...")
    carrinho.listarProdutos()
    
    print("\n4. Aplicando cupom...")
    carrinho.aplicarCupom("BLACKFRIDAY")
    
    print("\n5. Calculando total...")
    carrinho.calcularTotal()
    
    print("\n6. Alterando quantidade...")
    carrinho.alterarQuantidade("Smartphone", 2)
    
    print("\n7. Mostrando estatísticas...")
    carrinho.obterEstatisticas()
    
    print("\n8. Mostrando histórico...")
    carrinho.mostrarHistorico()
    
    print("\n9. Teste final - calculando total...")
    carrinho.calcularTotal()
    
    print("\nTESTE AUTOMÁTICO CONCLUÍDO!")


if __name__ == "__main__":
    print("Escolha o modo de execução:")
    print("1. Menu interativo")
    print("2. Teste automático")
    
    try:
        escolha = input("Digite sua escolha (1 ou 2): ")
        
        if escolha == "1":
            menu_principal()
        elif escolha == "2":
            teste_automatico()
        else:
            print("Opção inválida. Executando menu interativo...")
            menu_principal()
            
    except KeyboardInterrupt:
        print("\n\nSistema encerrado!")
    except Exception as e:
        print(f"Erro: {e}")
        print("Executando menu interativo como fallback...")
        menu_principal()