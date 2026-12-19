def exemplo1():
    for i in range(0, 51):
        print(i)

exemplo1()

def exemplo2():
    numero = int(input("Informe um numero: "))

    for i in range(0, 11):
        resultado = numero * i
        print(numero, "x", i, "=", resultado)
exemplo2()

def exemplo3():
    numero = int(input("Informe um numero inteiro e positivo: "))
    fatorial = 1

    for i in range(1, numero + 1):
        fatorial = fatorial * i

        print(fatorial)
exemplo3()

def exemplo4():
    palavra = input("Escreva qualquer palavra ")
    contador = 0

    for i in range(len(palavra)):
        if palavra[i].lower() in "aeiou":
            contador += 1
    print("Voagais: ", contador)
exemplo4()

def exemplo5():
    contador = 0
    soma = 0
    numero = int(input("Informe um numero inteiro e positivo: "))
    while numero != 0:
        contador += 1
        numero = int(input("Informe outro número (0 para sair): "))

    print("Quantidade de números digitados:", contador)
    print("Soma dos números:", soma)
exemplo5()

def exemplo6():
    contador = 0
    numeroS = 42
    numero = int(input("Informe um numero inteiro e positivo: "))
    
    while numero != numeroS:
        contador += 1

        if numero > numeroS:
            print("Menor")
        elif numero < numeroS:
            print("maior")

        numero = int(input("Tente novamente: "))

    contador += 1
    print("Acertou")        
exemplo6()

def exemplo7():
    #Peça uma nota válida entre 0 e 10 (inclusive). Enquanto o valor estiver fora desse intervalo, peça novamente.
    nota = float(input("Insira nota qualquer: "))
    contador = 0

    while nota < 0 or nota > 10:
        
        print("Nota inválida!")
        nota = float(input("Tente outra vez"))

    print("nota valida")
exemplo7()

def exemplo8():
    n = int(input("numero inteiro e positivo: "))
    contador = 0

    while n > 0:
        n = n // 10
        contador += 1
    print(contador)
exemplo8()

def exemplo9():
   contador = 0
   soma = 0
   idade = int(input("Idade: "))
   while idade >= 0:
        soma += idade
        contador += 1
        idade = int(input("Idade: "))
        
        if idade > 0:
            media = soma / contador
            print(media)
        else:
            print("Idade invalida")
exemplo9()

def exemplo10():
    n = int(input("Número inteiro e positivo: "))

    contador = 1

    while contador <= n:
        if n % contador == 0:
            print(contador)

        contador += 1
exemplo10()

def exemplo11():
    #Simule o tempo necessário para um investimento de R$ 1.000,00 dobrar de valor com juros compostos de 5% ao período usando while
    contador = 0
    valor = 1000
    jurosC = 0.05

    while valor < 2000:
        valor = valor*(1+jurosC)
        contador += 1

    print("Valor final:", round(valor, 2))
    print("Períodos necessários:", contador)
exemplo11()

def exemplo12():
    decimal = float(input("numero decimal: "))
    binario = ""

    while decimal > 0:
        resto = decimal % 2
        binario = str(resto) + binario
        decimal = decimal // 2        
    print(binario)
exemplo12()
