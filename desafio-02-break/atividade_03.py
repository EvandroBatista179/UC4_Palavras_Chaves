# Atividade 03 - Monitoramento de sensor
print('========== MONITORAMENTO DE SENSOR ==========')
limite_seguro = 80  # Limite ilustrativo em graus Celsius
continuar = 's'

while continuar == 's':
    temperatura = float(input('Digite a temperatura (°C): '))

    if temperatura > limite_seguro:
        print('Alerta: risco de superaquecimento')
        break

    print('Temperatura segura')
    continuar = input('Continuar leitura? (s/n): ').strip().lower()
