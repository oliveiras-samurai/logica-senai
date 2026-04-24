from datetime import  datetime

def calcular_idade_try():
    while True:
        try:
            ano_atual = datetime.now().year
            nascimento = int(input("Digite seu ano de nascimento: "))
            
            if nascimento > ano_atual:
                raise Exception
            else:
                idade = ano_atual - nascimento
                return idade
        except ValueError:
            print("Digite apenas numeros EX:2008")
        except Exception:
                print(f"Digite um ano menor que o atual")

     