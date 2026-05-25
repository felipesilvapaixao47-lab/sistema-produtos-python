def calcular_total(preco, quantidade):
    if preco < 0 or quantidade < 0:
        return None
    return preco * quantidade

def aplicar_desconto(total, desconto):
    if desconto < 0 or desconto > 100:
        return None
    return total * (1 - desconto / 100)
def calcular_total_geral(produtos):
    return sum(calcular_total(p["preco"], p["quantidade"]) for p in produtos)