num1 = 10
num2 = 20

soma = num1 + num2
sub = num1 - num2
mult = num1 * num2
div = num1 / num2
resto = num1 % num2
expo = num1 ** num2

print("Soma: ", soma)
print("Subtração: ", sub)
print("Multiplicação: ", mult)
print("Divisão: ", div)
print("Resto: ", resto)
print("Expoente: ", expo)

def exercicio1():
    base = float(input("Digite a base do retangulo: "))
    altura = float(input("Digite a altura do retangulo: ")) 
    area = base * altura
    perimetro = 2 * (base + altura)
    print("Área do retângulo: ", area)
    print("Perímetro do retângulo: ", perimetro)
    return area, perimetro  
    
exercicio1()
def exercicio2():
    lado = float(input("Digite o lado do quadrado: "))
    area = lado ** 2
    perimetro = 4 * lado
    print("Área do quadrado: ", area)
    print("Perímetro do quadrado: ", perimetro)
    return area, perimetro

exercicio2()
def exercicio3():
    pi = 3.14159
    raio = float(input("Digite o raio do círculo: "))
    area = pi * (raio ** 2)
    circunferencia = 2 * pi * raio
    print("Área do círculo: ", area)
    print("Circunferência do círculo: ", circunferencia)
    return area, circunferencia

exercicio3()
def exercicio4():
    lado1 = float(input("Digite o lado 1 do triângulo: "))
    lado2 = float(input("Digite o lado 2 do triângulo: "))
    lado3 = float(input("Digite o lado 3 do triângulo: "))
    perimetro = lado1 + lado2 + lado3
    print("Perímetro do triângulo: ", perimetro)
    return perimetro

exercicio4()
def exercicio5():
    num = int(input("Informe um numero inteiro: "))
    sucessor = num + 1
    print("O sucessor de", num, "é", sucessor)
    return sucessor

exercicio5()
def exercicio6():
    num1 = int(input("Informe o primeiro numero inteiro: "))
    num2 = int(input("Informe o segundo numero inteiro: "))
    quociente = num1 // num2
    resto = num1 % num2
    print("Quociente é de: ", quociente)
    print("Resto é de: ", resto)
    return quociente, resto

exercicio6()
def exercicio7():
    idade = int(input("Informe sua idade: "))
    idadeEmdias = idade * 365
    idadeEmMeses = idade * 12
    print("Sua idade em dias é: ", idadeEmdias)
    print("Sua idade em meses é: ", idadeEmMeses)
    return idadeEmdias, idadeEmMeses

exercicio7()
def exercicio8():
    Fahrenheit = float(input("Informe a temperatura em Fahrenheit: "))
    celsius = (Fahrenheit - 32) * 5 / 9
    print("A temperatura em Celsius é: ", celsius)
    return celsius

exercicio8()
def exercicio9():
    raio = float(input("Informe o raio lata: "))
    altura = float(input("Informe a altura da lata: "))
    volume = 3.14159 * (raio ** 2) * altura
    print("O volume da lata de oleo é: ", volume)
    return volume

exercicio9()
def exercicio10():
    num = int(input("Informe um numero inteiro: "))
    binario = bin(num)[2:].zfill(5)  # Preenche com zeros à esquerda para garantir 5 dígitos
    print("O numero em binario é: ", binario)
    return binario
exercicio10()

def exercicio11():
    nota1 = float(input("Digite a primeira nota: "))
    nota2 = float(input("Digite a segunda nota: "))
    media = (nota1 + nota2) / 2
    print("A média das notas é: ", media)
    return media
exercicio11()

def exercicio12():
    r1 = float(input("Informe o valor de R1: "))
    r2 = float(input("Informe o valor de R2: "))
    r3 = float(input("Informe o valor de R3: "))

    rParalelo = (r1 * r2) / (r1 + r2)
    rSerie = rParalelo + r3
    print("A resistencia equivalente em paralelo é: ", rParalelo)
    print("A resistencia equivalente em série é: ", rSerie)
    return rParalelo, rSerie
exercicio12()

def exercicio13():
    valor = int(input("Digite o valor a ser sacado: "))

    notaCem = valor // 100
    valor = valor % 100

    notaCinquenta = valor // 50
    valor = valor % 50

    notaVinte = valor // 20
    valor = valor % 20

    notaDez = valor // 10
    valor = valor % 10

    notaCinco = valor // 5
    valor = valor % 5

    notaDois = valor // 2
    valor = valor % 2

    notaUm = valor // 1
    valor = valor % 1

    print(f"Notas de R$ 100: {notaCem}")
    print(f"Notas de R$ 50: {notaCinquenta}")
    print(f"Notas de R$ 20: {notaVinte}")
    print(f"Notas de R$ 10: {notaDez}")
    print(f"Notas de R$ 5: {notaCinco}")
    print(f"Notas de R$ 2: {notaDois}")
    print(f"Notas de R$ 1: {notaUm}")

exercicio13()

def exercicio14():
    numero = int(input("Digite um número inteiro: "))

    if numero >= 0:
        print("O número é positivo.")
    else:
        print("O número é negativo.")  

    return numero
exercicio14()

def exercicio15():
    num = int(input("Digite um número inteiro: "))
    modulo = num % 2

    print("O número digitado é: ", num)
    print("O módulo do número digitado é: ", modulo)
    return num, modulo
exercicio15()

def exercicio16():
    a = int(input("Digite um número inteiro: "))
    b = int(input("Digite outro número inteiro: "))
    c = int(input("Digite mais um número inteiro: "))

    if(a > b and a > c):
        print("O maior numero é:", a)
    elif(b > a and b > c):
        print("O maior numero é:", b)
    else:
        print("O maior numero é:", c)

    return a, b, c
exercicio16()

def exercicio17():
    num1 = int(input("Digite o primeiro número inteiro: "))
    num2 = int(input("Digite o segundo número inteiro: "))
    num3 = int(input("Digite o terceiro número inteiro: "))

    if num1 <= num2 and num1 <= num3:
        soma = num2 + num3

    elif num2 <= num1 and num2 <= num3:
        soma = num1 + num3

    else:
        soma = num1 + num2

    print("A soma dos dois maiores números é:", soma)
    return soma

exercicio17()

