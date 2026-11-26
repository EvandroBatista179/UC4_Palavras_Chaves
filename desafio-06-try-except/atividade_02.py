# UC4 - ATIVIDADE 02 - DIVISAO PROTEGIDA

def dividir(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return 0


print("Resultado:", dividir(10, 2))
print("Resultado:", dividir(10, 0))
