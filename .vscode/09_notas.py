
nome = input("Informe o nome: ").strip().title()
nota1 = int(input("Informe a 1ª nota: "))
nota2 = int(input("Informe a 2ª nota: "))

media = (nota1+nota2)/2
print (f"media: {media}")
if media >= 7:
    print(f"{nome} esta aprovado")
elif media >= 5:
    print(f"{nome} esta de recuperação")
else:
    print(f"{nome} esta reprovado")
    