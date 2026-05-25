from produtos import cadastrar_produto, mostrar_produto, listar_produtos, buscar_produto, remover_produto
from calculos import calcular_total, aplicar_desconto, calcular_total_geral
from dados import salvar_dados, carregar_dados

def menu():
    print("\n1. Cadastrar produto")
    print("2. Ver total geral")
    print("3. Ver total geral com desconto")
    print("4. Listar produtos")
    print("5. Buscar produto")
    print("6. Remover produto")
    print("7. Sair")
    return input("Escolha uma opção: ")
def main():
    produtos = carregar_dados()
    print("Bem-vindo ao sistema de cadastro de produtos!")

    while True:
        opcao = menu()

        if opcao == "1":
            produto = cadastrar_produto()
            mostrar_produto(produto)
            produtos.append(produto)
            salvar_dados(produtos)
            print(f"Total de produtos cadastrados: {len(produtos)}")

        elif opcao == "2":
            if not produtos:
                print("Nenhum produto cadastrado!")
            else:
                total_geral = calcular_total_geral(produtos)
                print(f"Total geral: R${total_geral:.2f}")
                
        elif opcao == "3":
            try:
                if not produtos:
                    print("Nenhum produto cadastrado!")
                else:
                    total_geral = calcular_total_geral(produtos)
                    desconto = float(input("Digite o desconto (%): "))
                    total_com_desconto = aplicar_desconto(total_geral, desconto)
                    print(f"Total com desconto: R${total_com_desconto:.2f}")
            except ValueError:
                print("Entrada inválida! Por favor, digite um número.")
        elif opcao == "4":
            listar_produtos(produtos)

        elif opcao == "5":
            nome = input("Digite o nome do produto a ser buscado: ").strip().title()
            produto = buscar_produto(produtos, nome)
            if produto:
                mostrar_produto(produto)
            else:
                print(f"Produto '{nome}' não encontrado.")
        elif opcao == "6":
            nome = input("Digite o nome do produto a ser removido: ").strip().title()
            remover_produto(produtos, nome)
            salvar_dados(produtos)
        elif opcao == "7":
            print("Saindo...")
            break
        else:
            print("Opção inválida!")
if __name__ == "__main__":
    main()  