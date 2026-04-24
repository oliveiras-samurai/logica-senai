#cadastrar uma nota de 0 a 100
def solicitar_opcao():
    while True:
        try:
            opcao = int(input("Digite uma opção: "))
            if opcao > 4:
                raise Exception
            else:
                return opcao
            
        except ValueError:
            print("Digite somente números")
        except Exception:
            print("Digite uma opção de 0 a 4")
            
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
    opcao = solicitar_opcao()
    
    if opcao < 0 or opcao > 7:
        print("Opcao invalida, digite uma opção de 0 a 7")
    
    if opcao == 0:
        print("Saindo...")
        
    elif opcao == 1:
        try:
            nota = float(input("Digite uma nota de 0 a 100: "))
            lista_notas.append(nota)
            if nota > 100 or nota < 0:
                raise Exception
            else:
                lista_notas.append(nota)
        except Exception:
            print("Nota invalida, digite um valor de 0 a 100")
             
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
        
     