# UC4 - ATIVIDADE 03 - CONSUMO DE API (SIMULACAO)

import json


def consultar_api(cenario):
    if cenario == "timeout":
        raise TimeoutError("Tempo de resposta excedido")
    if cenario == "invalido":
        return "JSON invalido"
    return '{"status": "ok"}'


for cenario in ["sucesso", "timeout", "invalido"]:
    try:
        resposta = consultar_api(cenario)
        dados = json.loads(resposta)
        print(dados)
    except TimeoutError:
        print("Erro: tempo de resposta excedido.")
    except json.JSONDecodeError:
        print("Erro: JSON invalido.")
