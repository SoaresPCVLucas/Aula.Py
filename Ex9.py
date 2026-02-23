valores = []

quantidade = int(input("Informe quantos numeros: "))

for i in range (quantidade):
    valor = float(input("Informe um numero: "))
    valores.append(valor)

menor = min(valores)
maior = max(valores)
result = maior - menor

print(f"O menor numero e {menor}")
print(f"O maior numero e {maior}")
print(f"A diferença deles e {result} numeros.")