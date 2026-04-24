#despessas
opcao = ""
valor_total = 0
qtd = 0
while opcao != 0:
    print("[0] Sair")
    print("[1] Adicionar valor da despesa")
    print("[2] Mostrar a quantidade de despesas e o valor total")
    print("[3] Dividir com mais pessoas")
    opcao = int(input("Digite uma opção: "))
    
    
    if opcao == 0:
        print("Sair")
    elif opcao == 1:
        despesa = float(input("Digite o valor que deseja adicionar: "))
        valor_total = valor_total + despesa
        qtd = qtd + 1
    elif opcao == 2:
        print(f"despesas: {qtd} valor total: {valor_total}")
    elif opcao == 3:
        pessoas = int(input("Digite a quantidade de pessoas: "))
        dividir = valor_total / pessoas
        print(f"{dividir}")
     
    
    
