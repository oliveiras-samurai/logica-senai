#Pagar meia
nascimento = int(input("Digite o ano que você nasceu: "))
estado = input("Você é estudante: ")
ano = 2026
idade = ano - nascimento
if estado == "Sim" or idade >= 60:
    print("Meia")
else:
    print("Inteira")