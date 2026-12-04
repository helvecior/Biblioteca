
palavra = input("Digite a palavra ser verificada: ")

for i in range(len(palavra)):
  inverter_palavra = palavra [::-1]

if inverter_palavra == palavra:
    print(f"A palavra {palavra} é um palídromo.")
else:
    print(f"A palavra {palavra} não é um palídromo.")


    