# Atividade 03 - Monitoramento de sensor

print('========== MONITORAMENTO DE SENSOR ==========')

limite_seguro = 80
continuar = 's'

while continuar == 's':

    try:
        temperatura = float(input('Digite a temperatura (°C): '))

    except ValueError:
        print('Digite um número válido para a temperatura.')
        continue

    if temperatura > limite_seguro:
        print('Alerta: risco de superaquecimento')
        break

    print('Temperatura segura')

    continuar = input('Continuar leitura? (s/n): ').strip().lower()