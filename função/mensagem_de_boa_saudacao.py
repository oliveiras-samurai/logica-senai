#Mensagem de boa saudação
from datetime import datetime

def boa_saudacao(nome):
    hour = datetime.now().hour
    minute = datetime.now().minute
    hora = hour + (minute / 100)
    if hora >= 0 and hora < 5.01:
        print(f"Boa madrugada, {nome}")
    elif hora >= 5.01 and hora < 12.01:
        print(f"Bom dia, {nome}")
    elif hora >= 12.01 and hora < 19.00:
        print(f"Boa tarde, {nome}")
    elif hora >= 19.01 and hora < 23.59:
        print(f"Boa noite, {nome}")

nome = input("Digite seu nome: ")
boa_saudacao(nome)
