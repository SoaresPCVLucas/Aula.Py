num1 = int(input("Insira um numero: "))
num2 = int(input("Insira outro numero: "))

if num1 == num2:
    resultado = num1 + num2
    print(f"Ambos os numeros sao iguais, a soma é {resultado}")

else:
    resultado = num1 * num2
    print(f"Os numeros sao diferentes, a multiplicaçao é {resultado}")

if resultado > 100:
    print(f"O valor e maior que 100")

else:
    print(f"O resultado e menor que 100")