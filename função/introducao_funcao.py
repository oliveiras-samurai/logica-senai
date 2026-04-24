# como criar uma função
# Estrutura
# def nome():

def exibir_saudacao():
    print("Bom dia")
    
def solicitar_nome():
    nome = input("Digite seu nome: ")
    return nome

#vamor usar o retur quando precisar utilizar aquela informação
def somar():
    num1 = float(input("Digite um numero: "))
    num2 = float(input("Digite outro numero: "))
    resultado = num1 + num2
    return resultado

#Não preciso usar o return quando preciso só informar
def exibir_soma():
    num1 = float(input("Digite um numero: "))
    num2 = float(input("Digite outro numero: "))
    resultado = num1 + num2
    print(f"O resultado da soma é {resultado}")
    
#Usamos parametros para informar valores externos
#Usamos a virgula para separar os parametros
def somar(num1, num2):
    resultado = num1 + num2
    return resultado

n1 = float(input("Digite um numero: "))
n2 = float(input("Digite outro numero: "))

print(somar(n1, n2))
    

#exibir_saudacao()
    
#print(solicitar_nome())

exibir_soma()


idade = input("Digite sua idade: ")
nome = print("Digite seu nome: ")

print(idade)
print(nome)