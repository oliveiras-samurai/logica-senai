#gastos da viagem
distacia_percorrida = 90 
distancia_para_percorrer = 800 - 70
distancia_a_percorrer = distancia_para_percorrer - distacia_percorrida
litros_km = 7
preco_combustivel = 6.90
gasolina_a_gastar = distancia_a_percorrer / litros_km
dinheiro_a_gastar = gasolina_a_gastar * preco_combustivel
print(f"A quantidade de gasolina que sera gasta sera de: {gasolina_a_gastar}")
print(f"A quantidade de dinheiro que sera gasto sera de: {dinheiro_a_gastar} reais")