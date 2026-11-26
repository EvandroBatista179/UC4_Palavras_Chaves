# UC4 - DESENVOLVER ALGORITMOS
# ATIVIDADE 02 - IMPORTAÇÃO COM FALHAS

registros = [
    {"nome": "Ana"},
    {"nome": ""},
    {"nome": "Carlos"},
    {"nome": "   "},
    {"nome": "Maria"}
]

for registro in registros:
    if not registro["nome"].strip():
        continue

    print(f"Registro importado: {registro['nome']}")
