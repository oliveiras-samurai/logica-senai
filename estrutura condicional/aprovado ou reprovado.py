#Media de notas
nota1 = float(input("Digite a nota: "))
nota2 = float(input("Digite a nota: "))
soma = nota1 + nota2
media = 70
if soma > media:
    print("Aprovado")
elif soma == media:
    print("Aprovado")
else:
    print("Reprovado")