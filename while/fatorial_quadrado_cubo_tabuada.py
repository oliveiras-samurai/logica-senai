#fatorial quadrado cubo ou tabuada
opcao = ""
while opcao != 0:
    print("[1] Raiz quadrada")
    print("[2] Quadrado")
    print("[3] Cubo")
    print("[4] Tabuada")
    print("[5] Sair")
    opcao = float(input("Digite uma opção: "))
    numero = float(input("Digite um numero: "))
    
    if opcao == 1:
        raiz_quadrada = numero ** 0.5
        print(f"{raiz_quadrada}")
    elif opcao == 2:
        quadrado = numero * numero
        print(f"{quadrado}")
    elif opcao == 3:
        cubo = numero * numero * numero
        print(f"{cubo}")
    elif opcao == 4:
        t1 = numero * 1
        print(f"{numero} X 1 = {t1}")
        t2 = numero * 2
        print(f"{numero} X 2 = {t2}")
        t3 = numero * 3
        print(f"{numero} X 3 = {t3}")
        t4 = numero * 4
        print(f"{numero} X 4 = {t4}")
        t5 = numero * 5
        print(f"{numero} X 5 = {t5}")
        t6 = numero * 6
        print(f"{numero} X 6 = {t6}")
        t7 = numero * 7
        print(f"{numero} X 7 = {t7}")
        t8 = numero * 8
        print(f"{numero} X 8 = {t8}")
        t9 = numero * 9
        print(f"{numero} X 9 = {t9}")
        t10 = numero * 10
        print(f"{numero} X 10 = {t10}")
    elif opcao == 5:
        print("Sair")