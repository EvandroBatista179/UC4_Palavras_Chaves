# UC4 - DESENVOLVER ALGORITMOS
# ATIVIDADE 03 - EXCECAO PERSONALIZADA

class EstoqueInsuficiente(Exception):
    pass


def retirar(estoque, quantidade):
    if quantidade > estoque:
        raise EstoqueInsuficiente("Quantidade indisponível em estoque.")
    return estoque - quantidade

estoque = 10
try:
    quantidade = int(input("Quantidade solicitada: "))
    if quantidade <= 0:
        raise ValueError("Informe uma quantidade positiva.")
    estoque = retirar(estoque, quantidade)
    print(f"Estoque restante: {estoque}")
except (EstoqueInsuficiente, ValueError) as erro:
    print(f"Erro: {erro}")
