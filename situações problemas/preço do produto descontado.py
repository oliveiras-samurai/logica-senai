#Preço do produto descontado
produto = float(input("Digite o preço do produto: "))
desconto = produto * 5 / 100
preco_total = produto - desconto
print(f"O preço do produto é {preco_total}")
print(f"O preço descontado foi: {desconto}")