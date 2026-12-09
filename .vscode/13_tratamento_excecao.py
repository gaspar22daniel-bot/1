#tratamento de excecao
try:
   n1 = int(input("Informe o numero inteiro: "))
   print(f"o numero informado foi {n1}")
except Exception as e:
    print(f"não foi possivel verificar o numero. {e}")
    
    