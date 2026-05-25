from validacoes import validar_preco, validar_quantidade

def cadastrar_produto():
    nome = input("Digite o nome do produto: ").strip().title()
    while not nome:
        print("O nome do produto não pode ser vazio.")
        nome = input("Digite o nome do produto: ").strip().title()
    while True:
        try:
            preco = float(input("Digite o preço do produto: "))
            if not validar_preco(preco):
                print("Preço inválido. Digite um valor positivo.")
                continue
            quantidade = int(input("Digite a quantidade do produto: "))
            if not validar_quantidade(quantidade):
                print("Quantidade inválida. Digite um valor não negativo.")
                continue
            
        except ValueError:
            print("Entrada inválida. Digite um número válido.")
            continue
        break
    return {"nome": nome, "preco": preco, "quantidade": quantidade}

def mostrar_produto(produto):
    print(f"Produto: {produto['nome']}")
    print(f"Preço: R${produto['preco']:.2f}")
    print(f"Quantidade: {produto['quantidade']}")

def listar_produtos(produtos):
    if not produtos:
        print("Nenhum produto cadastrado!")
        return
    for idx, produto in enumerate(produtos, start=1):
        print(f"{idx}. {produto['nome']} - R${produto['preco']:.2f} - Quantidade: {produto['quantidade']}")
def buscar_produto(produtos, nome):
    for produto in produtos:
        if produto['nome'].lower() == nome.lower():
            return produto
    return None
def remover_produto(produtos, nome):
    produto = buscar_produto(produtos, nome)
    if produto:
        produtos.remove(produto)
        print(f"Produto '{nome}' removido com sucesso!")
    else:
        print(f"Produto '{nome}' não encontrado.")