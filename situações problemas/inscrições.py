import time
inscricoes = []
opcao = ""

while True:
    if opcao != 0:
        print("[0] Sair")
        print("[1] Inscrever")
        print("[2] Quantidade de pessoas inscritas")
        print("[3] Exibir pessoas inscritas")
        print("[4] Consultar nome na lista")
        opcao = int(input("Digite uma opção: "))
        print("------------------------------------")
        
        if opcao == 0:
            print("Saindo.")
            time.sleep(1)
            print("------------------------------------")
            print("Saindo..")
            time.sleep(1)
            print("------------------------------------")
            print("Saindo...")
            time.sleep(1)
            print("------------------------------------")
            print("Saiu!")
            print("------------------------------------")
            break
        if opcao == 1:
            
            while True:
                inscricoes_ad = input("Digite seu nome para a inscrição: ")
                print("------------------------------------")
                if inscricoes_ad in inscricoes:
                    print("Esse nome ja existe na lista")
                    print("------------------------------------")
                else:
                    inscricoes.append(inscricoes_ad)
                    print("Nome cadastrado com sucesso!")
                    print("------------------------------------")
                    break
                
        if opcao == 2:
            print(f"A quantidade de pessoas inscritas é: {len(inscricoes)}")
            print("------------------------------------")
        if opcao == 3:
            inscricoes.sort()
            for n, nome in enumerate (inscricoes):
                print(f"{n+1} - {nome}")
                print("------------------------------------")
        if opcao == 4:
            verificar_nome = input("Digite qual nome deseja verificar: ")
            print("------------------------------------")
            if verificar_nome in inscricoes:
                s_n = input("Nome encontrado! Deseja removê-lo? (s/n): ")
                print("------------------------------------")
                if s_n == "s":
                  inscricoes.remove(verificar_nome)
                  print("O nome foi removida das incrições!")
                  print("------------------------------------")
                elif s_n == "n":
                    print("Nome não removido das incrições")
                    print("------------------------------------")
            else:
                s_n_2 = input("Nome não encontrado! Deseja adicionalo? (s/n): ")
                print("------------------------------------")
                if s_n_2 == "s":
                    inscricoes.append(verificar_nome)
                    print("O nome foi adicionado nas inscrições")
                    print("------------------------------------")
                elif s_n_2 == "n":
                    print("Nome não adicionado nas incrições")
                    print("------------------------------------")