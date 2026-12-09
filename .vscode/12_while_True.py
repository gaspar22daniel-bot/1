# laço de repetição
while True:
    #menu
    print("1 - calcular a média do aluno")
    print("2 - sair do programa")
    opcao = input("opção desejada: ").strip()
    match opcao:
        case "1":
            aluno = input("Informe o nome do aluno: ").strip().title()
            nota1 = float(input("Informe a primeira nota: "))
            nota2 = float(input("Informe a segunda nota: "))
            #processamento
            media = (nota1 + nota2) / 2
            #saída de dados
            print(f"A média do {aluno} é {media:.2f}")
            if media >= 7:
                print(f"{aluno} está aprovado.")
            else:
                print(f"{aluno} está reprovado.")
            continue
        case "2":
            print("Saindo do programa...")
            break
        case _:
            print("Opção inválida. Tente novamente.")
            continue