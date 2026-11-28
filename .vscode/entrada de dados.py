#entrada de dados
nome = input("Informe seu nome: ").strip().title()
idade = int(input("Informesua idade: "))

#estrutura de decisão
if idade >= 18:
    print(f"{nome} é maior de idade.")
else:
    print(f"{nome} é menor de idade.")
    