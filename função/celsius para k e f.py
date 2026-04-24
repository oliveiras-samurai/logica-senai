#Celsius para Fahreinheit e kelvin
def c_para_k(celsius):
    celsius_kelvin = celsius + 273
    print(f"O valor em Kelvin é: {celsius_kelvin}")
def c_para_f(celsius):
    celsius_fahreinheit = celsius * 1.8 + 32
    print(f"O valor em Fahreinheit é: {celsius_fahreinheit}")
    
celsius = float(input("digite a quantidade de graus celsius: "))
c_para_f(celsius)
c_para_k(celsius)
