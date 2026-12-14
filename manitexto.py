#manipulaçao de string
#strip() remover espaços e quebras na extremidades
linha = " Olá, mundo!\n"
linha_limpa = linha.strip()
print(linha_limpa)
#count() contar ocorrencias
texto = "Olá, olá, mundo!"
print(texto.count("Olá"))
#split() dividir uma string
frase = "Eu amo comer amoras no café"
palavras = frase.split()

itens = "carro, moto, avião"
lista_itens = itens.split(",")
print(lista_itens)

frase2 = "Eu amo comer amoras no café da manhã"
palavras2 = frase2.split()
quantidade = palavras.count("amo")
print(quantidade)

#join() unir elementos
nomes = ["João", "Maria", "Pedro"]

com_virgula = ", ".join(nomes)
com_quebra = "\n".join(nomes)
print(com_virgula)
print(com_quebra)

#f-strings() formatação de strings
nome = "Maria"
idade = 34

print(f"Nome: {nome}")
print(f"Maiuscula: {nome.upper()}")
print(f"No proximo ano tera {idade + 1} anos")
print(f"É maior de idade? {idade >= 18}")

#largura e alinhamento
frutas = ["maçã", "banana", "laranja"]

for fruta in frutas:
    print(f"{fruta:12} {len(fruta):3}")

#casas decimais
pi = 3.14159265

print(f"pi: {pi:.1f}") #1 casa decimal
print(f"pi: {pi:6.1f}") #6 caracteres, 1 casa decimal
print(f"pi: {pi:.4f}") #4 casas decimais

#datas
from datetime import datetime

data = datetime.now()
print(f"{data}")
print(f"{data:%d%m%y}") #dia, mes, ano

#Substituição de texto e cifra ZENIT POLAR
#É simples e nao oferece segurança moderna. Tecnica simples de criptografia.

def zenit_polar_replace(text):
    replacements = [
        ("z", "p"), ("e", "o"), ("n", "l"), ("i", "a"), ("t", "r"), 
        ("Z", "P"), ("E", "O"), ("N", "L"), ("I", "A"), ("T", "R")
    ]

    for old, new in replacements:
        text = text.replace(old, new)
    return text

def main():
    phrase = "Genial, não é mesmo?"
    phrase = phrase.title()

    words = phrase.split()
    coded_words = [zenit_polar_replace(word) for word in words]
    coded_phrase = " ".join(coded_words)

    print("Original: ", phrase)
    print("coded: ", coded_phrase)

if __name__ == "__main__":
    main()

#Tratamento de exceções
try:
    with open("documento.txt", "r", encoding="utf-8") as arquivo:
        conteudo = arquivo.read()
except FileNotFoundError:
    print("Arquivo não encontrado.")
except PermissionError:
    print("Permissão negada para acessar o arquivo.")
except Exception as erro:
    print(f"Ocorreu um erro: {erro}")

"""
    FileNotFoundError: Arquivo ou diretório que se tentou acessar não existe.
    PermissionError: Não há permissão para realizar a operação.
    FileExistsError: Tentativa de criar arquivo/diretório que já existe; também pode ocorrer no cenário de renomeação descrito.
    IsADirectoryError: Tentativa de usar os.remove() em um diretório.
    OSError: Erro mais abrangente em operações do sistema, como tentar remover diretório não vazio.
"""

#Operações adicionais com arquivos: módulo os
#remover, renomear e subtituir
"""
import os
os.remove("teste.txt")#os.remove() é para arquivos, não diretórios.
os.rename("teste_alfa.txt", "teste_beta.txt")
os.replace("origem.txt", "destino.txt") #substitui o arquivo destino se existir
"""
#Manipulação de diretórios
#criar, remover diretorios
import os
os.mkdir("meu_diretorio")#criar diretório
os.rmdir("meu_diretorio")#remover diretório (deve estar vazio)
#listar conteudo scandir()
#import os
"""
with os.scandir("meu_diretorio") as entradas:
    for entrada in entradas:
        print("Nome:", entrada.name)
        print("Caminho:", entrada.path)
        print("É diretorio?", entrada.is_dir())
        print("É arquivo?", entrada.is_file()) 
        print("Informações:", entrada.stat())
"""
#mover arquivos com shutil
import shutil

def criar_diretorios(diretorios):
    for diretorio in diretorios:
        if not os.path.exists(diretorio):
            os.makedirs(diretorio)
            try:
                os.makedirs(diretorio)
                print(f"Diretório '{diretorio}' criado com sucesso.")
            except PermissionError:
                print(f"Permissão negada para criar o diretório '{diretorio}'.")
            except Exception as erro:
                print(f"Ocorreu um erro ao criar o diretório '{diretorio}': {erro}")

def mover_arquivos(diretorio_origem):
    for arquivo in os.listdir(diretorio_origem):
        caminho_arquivo = os.path.join(diretorio_origem, arquivo)

        if os.path.isfile(caminho_arquivo):
            extensao = arquivo.split(".")[-1].lower()

            if extensao in["pdf", "txt", "jpg"]:
                diretorio_destino = os.path.join(diretorio_origem, extensao)
                try:
                    shutil.move(caminho_arquivo, diretorio_destino)
                    print(f"{arquivo} movido para {diretorio_destino}.")
                except PermissionError:
                    print(f"Permissão negada para mover o arquivo '{arquivo}'.")
                except Exception as erro:
                    print(f"Ocorreu um erro ao mover o arquivo '{arquivo}': {erro}")
                else:
                    print(f"Extensao {extensao} não suportada")    

def main():
    diretorio_trabalho = "diretorio_trabalho"
    diretorios = [
        os.path.join(diretorio_trabalho, "pdf"),
        os.path.join(diretorio_trabalho, "txt"),
        os.path.join(diretorio_trabalho, "jpg")
    ]

    criar_diretorios(diretorios)
    mover_arquivos(diretorio_trabalho)

if __name__ == "__main__":
    main()








