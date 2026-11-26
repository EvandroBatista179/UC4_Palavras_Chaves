# UC4 - ATIVIDADE 01 - LEITURA DE ARQUIVO

from pathlib import Path

arquivo = Path(__file__).with_name("config.txt")

try:
    with arquivo.open("r", encoding="utf-8") as config:
        print(config.read())
except FileNotFoundError:
    pass
