#todo: crie um programa que receba do usuario o nome, a massa e 
# a altura,e calcule seu imc
#apos mostrar o imc, o programa deve informar de acordo com o
#valor do imc:
# imc < 18.5: usuario esta abixo do peso
#imc < 25: usuario no peso ideal
# imc < 30: usuario esta acima do peso
# imc <35: usuario esta obeso
#imc < 40: usuario esta com obesidade nivel 2
# se não estiver nenhum dos casos acima:
# usuario esta com obesidade morbida
nome = input("informe seu nome: ")
massa = int(input("informe sua massa: "))
altura = float(input("informe a sua altura: ").replace(",","."))
print ()
print (f"Nome: {nome}")
print (f"Massa: {massa}")
print (f"Altura: {altura}")
imc = massa/(altura*altura)
print (f"o seu imc é: {imc: .2f}")
if imc < 18.5:
    print("usuario esta abaixo do peso")
elif imc < 25:
    print("esta no peso ideal")
elif imc < 30:
    print("usuario esta acima do peso")
elif imc < 35:
    print("usuario esta obeso")
elif imc < 40:
    print("usuario esta com obesidade nivel 2")
else:
    print("usuario esta com obesidade morbida")

