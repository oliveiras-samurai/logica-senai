#IMC
def classificacao_imc():
    peso = float(input("Digite seu peso: "))
    altura = float(input("Digite sua altura: "))
    imc = peso / (altura * altura)
    if imc < 18.5:
        print(f"Seu IMC é: {imc} é você esta Magro")
    elif imc <= 24.9:
        print(f"Seu IMC é: {imc} é você esta Normal")
    elif imc <= 29.9:
        print(f"Seu IMC é: {imc} é você esta com Sobrepeso")
    elif imc >= 30:
        print(f"Seu IMC é: {imc} é você esta Obeso")
        
classificacao_imc()
