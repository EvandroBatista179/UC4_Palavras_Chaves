# UC4 - ATIVIDADE 01 - CÁLCULO DE DESCONTO

def calcular_desconto(valor):
    return valor * 0.9


valor = float(input("Digite o valor do produto: "))
preco_final = calcular_desconto(valor)
print(f"Preço final: R$ {preco_final:.2f}")
