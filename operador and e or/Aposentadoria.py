#para importar dunções externas precisamos usar o import
#from arquivo import nome_das_funcoes
from funcoes import calcular_idade_try
sexo = input("Digite seu sexo: ")
idade = calcular_idade_try()

if sexo == "feminino" and idade >= 62:
    print("pode se aponsentar")
elif sexo == "masculino" and idade >= 65:
    print("pode se aposentar")
else:
    print("não pode aposentar")