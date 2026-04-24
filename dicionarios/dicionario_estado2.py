from time import sleep

estados = []
opcao = ""


while True:
    if opcao != 0:
        print("[0] Sair")
        print("[1] Adicionar")
        print("[2] Listar todos")
        print("[3] Quantidade total")
        opcao = int(input("Digite uma opção: "))
        print("------------------------------------")
        
        if opcao == 0:
            print("Saindo.")
            print("------------------------------------")
            sleep(1)
            print("Saindo..")
            print("------------------------------------")
            sleep(1)
            print("Saindo...")
            print("------------------------------------")
            sleep(1)
            print("Saiu!")
            print("------------------------------------")
            break
        
        elif opcao == 1:
            dicionario_estado = {}
            dicionario_estado["nome"] = input("Digite o nome do estado: ")
            print("------------------------------------")
            dicionario_estado["população"] = input("Digite a quantidade de abitantes: ")
            print("------------------------------------")
            dicionario_estado["idh"] = input("Digite o idh do estado: ")
            print("------------------------------------")
            dicionario_estado["clima"] = input("Digite o clima do estado: ")
            print("------------------------------------")
            dicionario_estado["vegetação"] = input("Digite a vegetação do estado: ")
            print("------------------------------------")
            estados.append(dicionario_estado)
            
        elif opcao == 2:
            for chave, valor in dicionario_estado.items():
                print(f"{chave}: {valor}")
                
        elif opcao == 3:
            print(f"A quantidade de chaves no dicionario é: {len(dicionario_estado)}")
            