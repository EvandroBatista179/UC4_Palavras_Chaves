# UC4 - DESENVOLVER ALGORITMOS
# ATIVIDADE 02 - TIPO INCORRETO

def dobrar(valor):
    if not isinstance(valor, (int, float)) or isinstance(valor, bool):
        raise TypeError("O valor deve ser int ou float.")
    return valor * 2

valor = 10
try:
    print(f"Resultado: {dobrar(valor)}")
except TypeError as erro:
    print(f"Erro: {erro}")
