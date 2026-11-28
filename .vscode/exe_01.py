gasolina = float(input("informe o valor da gasolina: R$ ").replace(",","."))
etanol = float(input("informe o valor do etanol: R$ ").replace(",","."))
limite = (gasolina*0.75)
if etanol <= limite:
    print("vale a pena abastecer no etanol")
else:
    print("vale a pena abastecer na gasolina")









