while True:
    print("1 - calcular o imc")
    print("2 - sair do programa")
    try:
        opcao = int(input("opção desejada: "))
        match opcao:
            case 1:
                nome = input("Informe o nome: ").strip().title()
                massa = float(input("Informe a massa (kg): "))
                altura = float(input("Informe a altura (m): "))
                imc = massa / (altura ** 2)
                print(f"O IMC de {nome} é {imc:.2f}")
                continue
            case 2:
                break
            case _:
                print("Opção inválida.")
                continue
    except Exception as e:
        print(f"Não foi possível calcular o IMC. {e}")