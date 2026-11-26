# UC4 - DESENVOLVER ALGORITMOS
# ATIVIDADE 03 - FILA DE ATENDIMENTO

class Chamado:
    def __init__(self, numero, status):
        self.numero = numero
        self.status = status


fila = [
    Chamado(1, "aberto"),
    Chamado(2, "fechado"),
    Chamado(3, "aberto"),
    Chamado(4, "fechado")
]

for chamado in fila:
    if chamado.status == "fechado":
        continue

    print(f"Chamado {chamado.numero} em atendimento")
