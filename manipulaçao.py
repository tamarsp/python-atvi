
#Caminho relativo: Arquivo na mesma pasta do script
arquivo = open("doc.txt", "r")
#Absoluto: Caminho completo do arquivo no sistema windows
#arquivo = open("C:/Users/Usuario/Documents/doc.txt", "r")
##Absoluto: Caminho completo do arquivo no sistema linux
#arquivo = open("/home/usuario/Documents/doc.txt", "r")
"""r Leitura. É o modo padrão; o arquivo precisa existir.
w Escrita. Cria o arquivo se não existir; se existir, apaga o conteúdo anterior.
a Acrescenta conteúdo ao final. Cria o arquivo se não existir.
x Cria um novo arquivo; falha se ele já existir.
b Modo binário; combinado, por exemplo, com rb ou wb.
t Modo texto; é o padrão.
+ Atualização: permite leitura e escrita, combinado com outro modo (ex.: r+)."""

#Atributo dos arquivos
#name: Nome do arquivo
#mode: Modo de abertura do arquivo
#closed: Retorna True se o arquivo estiver fechado, False caso contrário
# consultando aatributos
arquivo = open("doc.txt", "r")
print(arquivo.name)
print(arquivo.mode)
print(arquivo.closed) #false
arquivo.close()
print(arquivo.closed) #true

# Fechar arquivo e usar with
#forma manual
arquivo = open("doc.txt", "r")
conteudo = arquivo.read()
arquivo.close()
#forma recomendada with
with open("doc.txt", "r", encoding="utf-8") as arquivo:
    conteudo = arquivo.read()

#Lendo arquivos de texto
#read()
with open("doc.txt", "r", encoding="utf-8") as arquivo:
    texto = arquivo.read()
    print(texto)
#readline()
with open("doc.txt", "r", encoding="utf-8") as arquivo:
    primeira = arquivo.readline()
    segunda = arquivo.readline()
    print(primeira, segunda)
#readlines()
with open("doc.txt", "r", encoding="utf-8") as arquivo:
    linhas = arquivo.readlines()
    print(linhas)

#Pecorrer lonha por linha
"""with open("dados.txt", "r", encoding="utf-8") as arquivo:
    for linha in arquivo:
        print(linha)"""

#cursor de leitura e seek()
with open("doc.txt", "r", encoding="utf-8") as arquivo:
    primeira_leitura = arquivo.read()
    segunda_leitura = arquivo.read()
    arquivo.seek(0)
    leitura_novamente = arquivo.read()

#Escrevendo arquivos
#write() escreve uma string
with open("doc.txt", "w", encoding="utf-8") as arquivo:
    arquivo.write("Escrevendo 1\n")
    arquivo.write("Escrevendo 2\n")
#writelines() escreve uma lista de strings
linhas = ["Linha 1\n", "Linha 2\n", "Linha 3\n"]
with open("doc.txt", "w", encoding="utf-8") as arquivo:
    arquivo.writelines(linhas)
#append() acrescenta conteúdo ao final do arquivo
with open("doc.txt", "a", encoding="utf-8") as arquivo:
    arquivo.write("Conteudo adicional\n")
#capturar, transformar e sobrescrever texto    
#programa de normalização de terxto
def main():
    print("Digite suas frases. Digite 'sair' para encerrar.")
    frases = []

    while True:
        entrada = input(">")
        if entrada.lower() == "sair":
            break
        frases.append(entrada)

    with open("doc.txt", "w", encoding="utf-8") as arquivo:
        for frases in frases:
            arquivo.write(frases + "\n")
    
    dados_modificados = []
    with open("doc.txt", "r", encoding="utf-8") as arquivo:
        for linha in arquivo:
            dados_modificados.append(linha.strip().upper())

    with open("doc.txt", "w", encoding="utf-8") as arquivo:
        for linha in dados_modificados:
            arquivo.write(linha + "\n")

    print("Arquivo sobrescrito com sucesso!")

    if __name__ == "__main__":
        main()









