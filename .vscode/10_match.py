x = float (input("informe o valor de x: "))
y = float (input("informe o valor de y: ")) 
#menu
print ("1 -soma")
print ("2 - subtração")
print ("3 - multiplicação")
print ("4 - divisão")
opcao = input("opção desejada: ").strip()
match opcao:
    case "1":
        print (f"a soma dos numeros é {x+y}")
    case "2":
        print (f"a subtração dos numeros é {x-y}")
    case "3":
        print (f"a multiplicação dos numeros é {x*y}")
    case "4":
        print (f"a divisão dos numeros é {x/y}")
    case _:
        print ("opção inválida")
