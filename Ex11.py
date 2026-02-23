nome = (input("Olá, vamos calcular sua media escolar, primeiro me informe seu nome:"))
Geo = int(input ("Qual foi sua nota em Geografia? "))
Port = int(input ("Qual foi sua nota em Portugues? "))
Mat =  int(input ("Qual foi sua nota em Matematica? "))
Fis = int(input ("Qual foi sua nota em Fisica? "))
Ing = int(input("Qual foi sua nota em Ingles?" ))

nota = (Geo + Port + Mat + Fis) / 5

print ("Verifacamos que sua media e de", nota)

if nota > 60:
    print("Voce esta APROVADO!!!")
else:
    print("Voce esta Reprovado")