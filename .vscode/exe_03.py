#crie um programa para um cinema, onde um usuario informa onome
#e a idade, e em seguida, limpa o terminal e exibe uma lista de
#5 filmes, sua respectivas salas e a classificação indicativa.
#o usuario devera ecolher a sala de filme desejado, e o programa
#devera imprimir o igresso e encerrar, caso o usuario tenha a
#idade minima para ver o filme. senão, o progrograma deve bloquear
#a entrada do usuario e re-exibir o menu par que o mesmo possa
#escolher outro filme.

# Cadastro dos filmes
import os
filmes = [
    {"nome": "Divertidamente 2", "sala": 1, "classificacao": "Livre", "idade": 0},
    {"nome": "Homem-Aranha", "sala": 2, "classificacao": "10 anos", "idade": 10},
    {"nome": "Jurassic World", "sala": 3, "classificacao": "12 anos", "idade": 12},
    {"nome": "Velozes e Furiosos", "sala": 4, "classificacao": "14 anos", "idade": 14},
    {"nome": "Coringa", "sala": 5, "classificacao": "18 anos", "idade": 18}
]

# Entrada dos dados do usuário
nome = input("Digite seu nome: ")

while True:
    try:
        idade = int(input("Digite sua idade: "))
        if idade < 0:
            print("Idade inválida!")
            continue
        break
    except ValueError:
        print("Digite uma idade válida!")

# Loop do menu
while True:
    print("\n" + "=" * 45)
    print("       CINEMA - MENU DE FILMES")
    print("=" * 45)

    for i, filme in enumerate(filmes, start=1):
        print(f"{i} - {filme['nome']} | Sala {filme['sala']} | Classificação: {filme['classificacao']}")

    print("0 - Sair")
    print("=" * 45)

    try:
        opcao = int(input("Escolha um filme: "))
    except ValueError:
        print("Digite uma opção válida!")
        input("Pressione ENTER para continuar...")
        continue

    if opcao == 0:
        print("Obrigado pela visita!")
        break

    if opcao < 1 or opcao > len(filmes):
        print("Opção inválida!")
        input("Pressione ENTER para continuar...")
        continue

    filme_escolhido = filmes[opcao - 1]

    if idade < filme_escolhido["idade"]:
        print("\nACESSO NEGADO!")
        print(f"Este filme exige idade mínima de {filme_escolhido['idade']} anos.")
        print("Escolha outro filme.")
        input("\nPressione ENTER para voltar ao menu...")
        continue

    # Impressão do ingresso
    os.system("cls")

    print("=" * 45)
    print("          INGRESSO DE CINEMA")
    print("=" * 45)
    print(f"Cliente: {nome}")
    print(f"Idade: {idade} anos")
    print(f"Filme: {filme_escolhido['nome']}")
    print(f"Sala: {filme_escolhido['sala']}")
    print(f"Classificação: {filme_escolhido['classificacao']}")
    print("=" * 45)
    print("       BOM FILME! DIVIRTA-SE!")
    print("=" * 45)
    break
