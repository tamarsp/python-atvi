def exemplo1():
    numero = int(input("Informe um numero de 1 a 7: "))

    if(numero == 1):
        print("Domingo")
    elif(numero == 2):
        print("Segunda-feira")
    elif(numero == 3):
        print("Terça-feira")
    elif(numero == 4):
        print("Quarta-feira")
    elif(numero == 5):
        print("Quinta-feira")
    elif(numero == 6):
        print("Sexta-feira")
    elif(numero == 7):
        print("Sábado")
    else:
        print("Número inválido. Digite um número de 1 a 7.")

    return numero
exemplo1()

def exemplo2():
    caractere = input("Digite um caractere: ")

    if caractere.lower() in "aeiou":
        print("É uma vogal.")
    elif caractere.isalpha():
        print("É uma consoante.")
    elif caractere.isdigit():
        print("É um número.")
    else:
        print("É um caractere especial.")

    return caractere
exemplo2()

def exemplo3():
    renda = float(input("Digite o valor da renda: "))
    emprestimo = float(input("Digite o valor do empréstimo: "))
    parcela = float(input("Digite o valor da parcela: "))

    limite_emprestimo = renda * 10
    prestacao = emprestimo / parcela
    limite_prestacao = renda * 0.30

    if emprestimo <= limite_emprestimo and prestacao <= limite_prestacao:
        print("Empréstimo aprovado.")
    else:
        print("Empréstimo não aprovado.")

    return renda, emprestimo, parcela
exemplo3()

def exemplo4():
    exame1 = float(input("Digite a primeira nota: "))
    exame2 = float(input("Digite a segunda nota: "))
    exame3 = float(input("Digite a terceira nota: "))
    exame4 = float(input("Digite a quarta nota: "))
    exame5 = float(input("Digite a quinta nota: "))

    if exame1 >= 70 and exame2 >= 70 and exame3 >= 70 and exame4 >= 70 and exame5 >= 70:
        print("Passou em todos os exames.")

    elif exame1 >= 70 and exame2 >= 70 and exame4 >= 70 and exame3 < 70 and exame5 < 70:
        print("passou em I, II e IV, mas não em III ou V")

    elif exame1 >= 70 and exame2 >= 70 and (exame3 >= 70 or exame4 >= 70) and exame5 < 70:
        print("passou em I e II, III ou IV, mas não em V")

    else:
        print("Reprovado")

exemplo4()

def exemplo5():
    ano = int(input("Informe o ano:"))

    if (ano % 4 == 0 and ano % 100 != 0) or (ano % 400 == 0):
        print("O ano informado é bissexto.")
    else:
        print("O ano informado não é bissexto.")

        return ano
exemplo5()

def exemplo6():
    #lista primeiro
    unidades = ["","um", "dois", "três", "quatro", "cinco", "seis", "sete", "oito", "nove"]

    dezenasEspeciais = ["dez", "onze", "doze", "treze", "quatorze", "quinze", "dezesseis", "dezessete", "dezoito", "dezenove"]

    dezenas = ["", "", "vinte", "trinta", "quarenta", "cinquenta", "sessenta", "setenta", "oitenta", "noventa"]

    #recebe o numero
    numero = int(input("Digite um número de 1 a 100: "))

    if numero < 1 or numero > 100:
        print("Número inválido. Digite um número de 1 a 100.")
    elif numero == 100:
        print("cem")
    elif numero < 10:
        print(unidades[numero])
    elif numero < 20:
        print(dezenasEspeciais[numero - 10])
    else:
        dezena = numero // 10
        unidade = numero % 10
        if unidade == 0:
            print(dezenas[dezena])
        else:
            print(dezenas[dezena] + " e " + unidades[unidade])


    return numero
exemplo6()

def exemplo7():
    for i in range(1, 101):
        print(i)

    return None
exemplo7()

def exemplo7():
    for i in range(100, 0, -1):
        print(i)

    return None
exemplo7()

def exemplo8():
    for i in range(0, 102, 2):
        print(i)
    return None
exemplo8()

def exemplo9():
    soma = 0
    for i in range(1, 101):
        print(i)
        soma += i

    print("soma ´é: ", soma)

exemplo9()

def exemplo10():
    soma = 0
    for i in range(5):
        numero = int(input("Digite um número: "))
        soma += numero

    media = soma / 5
    print("A média dos números digitados é: ", media)
exemplo10()

def exemplo11():
    a = int(input("Digite o valor de A (número inteiro e positivo): "))
    b = int(input("Digite o valor de B (número inteiro e positivo): "))
    quociente = 0

    for i in range(a):
        if a >= b:
            a -= b
            quociente += 1
        else:
            break

    print("O quociente da divisão de A por B é: ", quociente)
exemplo11()

def exemplo12():
    a = int(input("Digite o valor de A: "))
    b = int(input("Digite o valor de B: "))

    if a <= 0 or b <= 0:
        print("Digite números positivos!")
        return

    for i in range(a):
        if a >= b:
            a -= b
        else:
            break

    print("O resto da divisão é:", a)

exemplo12()

def exemplo13():
    numero = int(input("Digite um número: "))

    for dado1 in range(1, 7):
        for dado2 in range(1, 7):

            if dado1 + dado2 == numero:
                print(dado1, " + ", dado2)

exemplo13()

def exemplo14():

    numero = int(input("Digite um número: "))

    a = 1
    b = 1
        
    for i in range(numero):
        print(a)
        c = a + b
        a = b
        b = c
                
exemplo14()

def exemplo15():
    pais_A = 5000000
    pais_B = 7000000
    taxa_A = 0.03
    taxa_B = 0.02
    ano = 0

    while pais_A <= pais_B:
        pais_A += pais_A * taxa_A
        pais_B += pais_B * taxa_B
        ano += 1

    print("O país A ultrapassará o país B em", ano, "anos.")
    
exemplo15()
