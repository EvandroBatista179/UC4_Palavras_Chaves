# UC4 - DESENVOLVER ALGORITMOS
# ATIVIDADE 01 - RELATÓRIO FILTRADO

vendas = [150, 0, 230, 0, 80]

for venda in vendas:
    if venda == 0:
        continue

    print(f"Venda: R$ {venda:.2f}")
