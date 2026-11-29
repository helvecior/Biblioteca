#escolha1
def area_of_circle(raio):
    pi = 3.14159
    result = pi * raio * raio
    return result

#escolha2
def area_of_square(side):
    result = side * side
    return result

#escolha3
def area_of_triangle(base, height):
    result = (base * height) / 2 
    return result

#escolha4
def area_of_rectangle(base, height):
    result = base * height
    return result


# Início do Programa

def menu():

    print("\nSeja bem-vindo à calculadora de áreas de formatos geométricos!\n")

    print("[1. Círculo | 2. Quadrado | 3. Triângulo | 4. Retângulo]")
    choice = int(input("Insira o número correspondente a sua escolha: "))

    if choice == 1: 
        raio = int(input("Qual o valor do raio do círculo que deseja calcular a área? "))
        print(f"The area of a circle which side is {raio} is equal to {area_of_circle(raio)}")
        area_of_circle(raio)
        

    elif choice == 2: 
        side = int(input("Qual o valor do lado do quadrado que deseja calcular a área? "))
        print(f"The area of the square with side length={side} is equal to {area_of_square(side)}")
        area_of_square(side)


    elif choice == 3: 
        base = int(input("Qual o valor da base do triângulo que deseja calcular a área? "))
        height = int(input("Qual o valor da altura do triângulo que deseja calcular a área? "))
        print(f"The area of a the triangle with base length={base} and heigth={height} is equal to {area_of_triangle(base,height)}")
        area_of_triangle(base, height)


    elif choice == 4: 
        base = int(input("Qual o valor da base do retângulo que deseja calcular a área? "))
        height = int(input("Qual o valor da altura do retângulo que deseja calcular a área? "))
        print(f"The area of the rectangle with base={base} and height={height} is equal to {area_of_rectangle(base,height)}")
        area_of_rectangle(base, height)


def main():
    menu()


main()