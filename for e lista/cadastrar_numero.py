#cadastrar uma nota de 0 a 100
opcao = ""
lista_notas = []
media = 220 / 4



while opcao != 0:
    print("[0] Sair")
    print("[1] Adicionar uma nota")
    print("[2] Quantidade de notas")
    print("[3] Notas em ordem crecente")
    print("[4] Quais estão abaixo da média")
    print("[5] Quais estão acima da média")
    print("[6] Média da notas")
    print("[7] Maior e Menor nota")
    opcao = int(input("Digite uma opção: "))
    
    
    if opcao == 0:
        print("Sair")
    elif opcao == 1:
        nota = float(input("Digite uma nota de 0 a 100: "))
        lista_notas.append(nota)
    elif opcao == 2:
        print(f"A lista possui {len(lista_notas)} numeros")
    elif opcao == 3:
        lista_notas.sort()
        print(f"{lista_notas}")
    elif opcao == 4:
        media = sum(lista_notas) / len(lista_notas)
        abaixo = 0
        for notas in lista_notas:
            if notas < media:
                abaixo += 1
        print(f"A quantidade de notas que estão abaixo da média é: {abaixo}")
    elif opcao == 5:
        media = sum(lista_notas) / len(lista_notas)
        acima = 0
        for notas in lista_notas:
            if notas > media:
                acima += 1
        print(f"As quantidade de notas que estão acima da média é: {acima}")
    elif opcao == 6:
        media = sum(lista_notas) / len(lista_notas)
        print(f"A média é {media}")
    elif opcao == 7:
        maior = max(lista_notas)
        menor = min(lista_notas)
        print(f"A Maior nota é {maior} enquanto a menor nota é {menor}")
    
        