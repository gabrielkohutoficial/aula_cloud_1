#progama para identificar se um número é par ou impar

#pede para o usuário digitar um múmero
numero = int(input("dugite um número"))
if numero % 2 == 0:
    print(f"o numero {numero} é PAR.")
else:
    print(f"o numero {numero} é IMPAR.")