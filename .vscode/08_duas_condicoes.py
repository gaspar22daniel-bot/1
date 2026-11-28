#entrada d edados
massa = float(input("informe sua massa muscular: ").replace(",","."))
altura = float (input("infome sua altura: ").replace(",","."))

if massa <= 140 and altura >= 1.15:
    print(f"Entrada permitida.")
else:
    print(f"Entrada negada.")

