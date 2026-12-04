while True:

    palavra = input("Insira uma palavra para retornar se é palíndroma ou não: ")
    
    for i in range (len(palavra)):
        inverter_palavra = palavra[::-1]

    if inverter_palavra == palavra:
        print("É palíndroma!")

    else:
        print ("Não é palíndroma!")
    
    escolha = input("Digite sim para continuar |  Digite nao para sair do laço de repetição: ")

    if escolha == "sim":
        continue
    elif escolha == "nao":
        break
    else:
        print("Valor inválido. Programa fechado!")
        break



