try:
    nome = input("Informe o nome: ").strip() .title()
    idade = int(input("Informe a idade: "))
    altura = float(input("Informe a altura: "))
    print(f"Nome: {nome}")
    print(f"Idade: {idade}")
    print(f"Altura: {altura}")
except Exception as e:
    print(f"não foi possivel verificar as informações. {e}.")
