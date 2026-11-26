# Atividade 01 - Busca em lista
print('========== BUSCA EM LISTA ==========')
cpf_alvo = input('Digite o CPF-alvo: ')

# CPFs fictícios para fins didáticos
cpfs = ['11111111111', '22222222222', '33333333333']

for cpf in cpfs:
    if cpf == cpf_alvo:
        print('CPF localizado')
        break
else:
    print('CPF não encontrado')
