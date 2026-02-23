mat = int(input("Informe sua nota em Matematica: "))
port = int(input("Informe sua nota em Portugues: "))
geo = int(input("Informe sua nota em Geografia: "))
hist = int(input("Informe sua nota em Historia: "))
eng = int(input("Informe sua nota em Ingles: "))

nota = (mat + port + geo + hist + eng) / 5

print(f"Sua media foi de {nota}")

if (nota < 100):
    print(f"Você está abaixo da media, como bonus você ganhara +5pts, sua nota sera {nota + 5}")
else:
    print("Você esta acima da media, Parabens")