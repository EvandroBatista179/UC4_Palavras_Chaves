# UC4 - DESENVOLVER ALGORITMOS
# ATIVIDADE 03 - FLUXO CONDICIONAL PREPARADO

print("========== SISTEMA DE LOGIN ==========")

perfil = input("Digite o perfil: ").strip().lower()

if perfil == "administrador":
    print("Acesso de administrador")

elif perfil == "usuario":
    print("Acesso de usuario")

elif perfil == "convidado":
    pass

else:
    print("Perfil invalido")