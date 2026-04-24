#1- Crie uma lista com os nomes de 6 objetos 
lista = ['lapis','estojo','bolsa','cadeira','mesa','caneta']

#2- Adicione mais um objeto ao final da lista 
lista.append("porta")

#3- acesse o objeto que esta na segunda posição e exiba-o
print(lista[1])

#4- Remova um objeto que esta na e exiba-o
remover = lista.pop(0)
print(f"O objeto {remover} foi removido")

#5- Exiba o tamanho da lista
print(f"A lista possui {len(lista)} objetos")

#6- Mostre todos os itens com o for
for objetos in lista:
    print(objetos)
    
#7- Verifique se cadeira está na lista. Se sim remova-a, senão adicione
if "cadeira" in lista:
    lista.remove("cadeira")
    print("A cadeira foi removida")
else:
    lista.append("cadeira")
    print("A cadeira foi adicionada a lista")
    
#8- Ordene a lista em ordem alfabética, exiba o antes e o depois
print(f"{lista}")
lista.sort()
print(f"{lista}")

#9- Exiba o primeiro e o último objeto e exiba eles
print(lista[0])
print(lista[-1])

#10- Limpe toda a lista
lista.clear()


#Lista de numeros
idades = [5, 18, 1, 64]
print(f"Maior idade3 {max(idades)}")
print(f"Menor idade {min(idades)}")
print(f"Soma das idade {sum(idades)}")