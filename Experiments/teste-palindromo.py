while True:
  
  palavra = input("Digite a palavra ou número a ser verificado: ")

  for i in range(len(palavra)):
    inverter_palavra = palavra [::-1]

  if inverter_palavra == palavra:
      print(f"\nA palavra {palavra} é um palídromo.\n")
  else:
      print(f"A palavra {palavra} não é um palídromo.\n")

  escolha = (input(
            "Deseja testar mais palavras ou números?\n\n" \
            "-Digite sim para prosseguir com o teste novo\n" \
            "-Digite não para sair do teste:  " 
            ))

  if escolha == "sim":
    continue
  
  elif escolha == "não":
    break
  
  else:
    print(f"Valor inválido. Fechando o teste !")
    break



    