# UC4 - ATIVIDADE 02 - VALIDADOR DE CPF

def validar_cpf(cpf):
    cpf = cpf.strip().replace(".", "").replace("-", "")
    if len(cpf) != 11 or not cpf.isascii() or not cpf.isdigit():
        return False
    if cpf == cpf[0] * 11:
        return False
    for tamanho in (9, 10):
        soma = sum(int(cpf[i]) * (tamanho + 1 - i)
                   for i in range(tamanho))
        digito = (soma * 10 % 11) % 10
        if digito != int(cpf[tamanho]):
            return False
    return True


cpf = input("Digite o CPF: ")
print("CPF válido" if validar_cpf(cpf) else "CPF inválido")
