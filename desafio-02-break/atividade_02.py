# Atividade 02 - Validação de senha
print('========== VALIDAÇÃO DE SENHA ==========')
tentativas = 0
senha_correta = '1234'  # Senha fictícia para fins didáticos

while tentativas < 3:
    senha = input('Digite a senha: ')

    if senha == senha_correta:
        print('Acesso permitido')
        break

    tentativas += 1

    if tentativas < 3:
        print('Senha incorreta')
else:
    print('Acesso bloqueado')
