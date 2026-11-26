# UC4 - ATIVIDADE 03 - MÉDIA PONDERADA

def media_ponderada(notas, pesos):
    if len(notas) != len(pesos) or sum(pesos) == 0:
        return None
    total = 0
    for nota, peso in zip(notas, pesos):
        total += nota * peso
    return total / sum(pesos)


notas = [7.5, 8.0, 9.0]
pesos = [2, 3, 5]
media = media_ponderada(notas, pesos)
if media is None:
    print("Notas ou pesos inválidos")
else:
    print(f"Média ponderada: {media:.2f}")
