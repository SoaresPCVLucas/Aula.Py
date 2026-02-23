valores = []

for i in range(5):
    valor = float(input("Digite um numero: "))
    valores.append(valor)

menor = min(valores)
minimo_indice = valores.index(min(valores))

print(f"O menor valor é {menor}, e ele se encontra em {minimo_indice} na lista.")