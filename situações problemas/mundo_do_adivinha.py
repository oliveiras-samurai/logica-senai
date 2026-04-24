#Mundo do adivinha
import random

def solicitar_nota():
    while True:
        try:
            nota = int(input("Digite uma número de 0 a 100"))
            if nota >= 0 or nota <= 100:
                return nota
            else:
                raise Exception
        except ValueError:
            print("Digite seomente números. EX: 80")
        except Exception:
            print("Digite um número de 0 a 100")
            
            
mundo_do_adivinha = print("Bem vindo ao Mundo do Adivinha")
explicacao = print("Ola jogador irei explicar como este jogo ira funcionar, você devera selecionar a opções abaixo para começar o jogo, assim a maquina ira gerar um numero de 1 a 100 você ira tentar adivinhar esse numero a cada tentativa o jogo ira falar se seu chute está maior ou menor do numero gerado.")
opcao = 1

def solicitar_opcao():
    while True:
        try:
            opcao = int(input("Você quer Jogar? (1 para sim, 2 para não): "))
            if opcao > 2 or opcao < 1:
                raise Exception
            else:
                return opcao
        except Exception:
            print("Opção invalida, digite uma opção de 1 a 2")

while True:
    opcao = solicitar_opcao()
    if opcao == 1:
        num_aleatorio = random.randint(0, 100)
        while True:
            try:
                chute = int(input("Digite seu chute: "))
                if chute > 100 or chute < 0:
                    raise Exception
            except Exception:
                print("Numero invalido, chute um numero de 0 a 100")
            else:
                if chute > num_aleatorio:
                    print("Seu chute foi maior que o numero gerado")
                elif chute < num_aleatorio:
                    print("Seu numero foi menor que o numero gerado")
                else:
                    print("Parabéns você acertou o numero")
                    break
    elif opcao == 2:
        print("Saindo...")
        break