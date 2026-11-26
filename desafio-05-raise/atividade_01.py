# UC4 - DESENVOLVER ALGORITMOS
# ATIVIDADE 01 - VALIDACAO DE SALDO

def sacar(saldo, valor):
    if valor > saldo:
        raise ValueError("Saldo insuficiente.")
    return saldo - valor

saldo = 500.0
try:
    valor = float(input("Valor do saque: R$ "))
    if valor <= 0:
        raise ValueError("Informe um valor positivo.")
    saldo = sacar(saldo, valor)
    print(f"Saldo atual: R$ {saldo:.2f}")
except ValueError as erro:
    print(f"Erro: {erro}")
