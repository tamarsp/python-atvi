#Declaração de variáveis basicos
nome = "Clara" #string str
idade = 35 #int 
altura = 1.70 #float
ativo = True #boolean

#Operadores matemáticos
soma = 10 + 5
subtracao = 10 - 5
multiplicacao = 10 * 5
divisao = 10 / 5
divisao_inteira = 10 // 3
resto = 10 % 3
potencia = 2 ** 3

#Coleções primitivas
Lista = [1, 2, 3, 4, 5] #list mutavel, ordenada, aceita duplicidade
Tupla = (1, 2, 3, 4, 5) #tuple imutavel, ordenada, rapida e seguro
Dicionario = {"nome": "Clara", "idade": 35, "altura": 1.70} #dict mutavel, pares chave-valor, nao ordenada
Conjunto = {1, 2, 3, 4, 5} #set mutavel, nao ordenada, nao aceita duplicidade

#manipulao avançada de strings
#metodos embutidos de string
s = "Olá, mundo!"
s_limpa = s.strip() #remove espaços em branco no inicio e no final
s_maiusculo = s_limpa.upper() #converte para maiusculo
s_minusculo = s_limpa.lower() #converte para minusculo
s_substituido = s_limpa.replace("mundo", "universo")
s_palavras = s_limpa.split(" ")
unido = "-".join(s_palavras)

#Slicing de strings[inicio:fim:passo]
texto = "Desenvolvimento"
faria = texto[0:7] #Desenvolv
inverso = texto[::-1] #otnemelopseD

#Estrutura de dados integrados
dados = {"id": 101, "nome": "Maria", "tags": ["admin", "user"]}
cargo = dados.get("cargo", "Convidado")

set_a = {1, 2, 3}
set_b = {3, 4, 5}
intersecao = set_a & set_b
diferenca = set_a - set_b

#ESTRUTURAS DE CONTROLE E ITERAÇÃO
#pattern matching
comando = "iniciar"
match comando:
    case "iniciar":
        print("Iniciando o sistema...")
    case "parar":
        print("Parando o sistema...")
    case _:
        print("Comando desconhecido.")

#enumerete e zip
nomes = ["Alice", "Bob", "Charlie"]
idades = [25, 30, 35]
for idx, (nome, idade) in enumerate(zip(nomes, idades)):
    print(f"{idx}: {nome} tem {idade} anos.")



#Controles de fluxo
#if else
nota = 10
if nota >= 7:
    print("Aprovado")
else:
    print("Reprovado")
#Loop for com range
for i in range(5):
    print(f"item {i}")

#Loop while
contador = 0
while contador < 2:
    print(f"contador {contador}")
    contador += 1

#Funçoes e Módulos
def calcular_total(preco: float, imposto: float = 0.05) -> float:
    return preco * (1 + imposto)
    
total = calcular_total(100.0, imposto = 0.10)
print(total) 

# Expressao lambda (função anonima)
dobro = lambda x: x*2
print(dobro(5))

#funçoes avançadas
def processar_dados(*args, **kwargs):
    print("Posicionais:", args)
    print("Nomeados:", kwargs)
processar_dados(1, 2, status = "Ok", codigo = 200)
# criando um decorador
def meu_decorador(funcao):
    def wrapper(*args, **kwargs):
        print("Antes da execulçao")
        resultado = funcao(*args, **kwargs)
        print("Depois da execulçao")
        return resultado
    return wrapper
@meu_decorador
def saudacao(nome):
    return f"Olá, {nome}!"

saudacao("Mel")

# Orientalão objeto POO
class Veiculo:
    def __init__(self, marca: str, modelo: str):
        self.marca = marca
        self.modelo = modelo
    def descricao(self):
        return f"Veículo: {self.marca} {self.modelo}"

    #herança
class CarroEletrico(Veiculo):
    def __init__(self, marca: str, modelo: str, bateria_kwh: int):
        super().__init__(marca, modelo)
        self.bateria_kwh = bateria_kwh

meu_carro = CarroEletrico("Tesla", "Model 3", 75)
print(meu_carro.descricao())

# Tratamento de exceções
try:
    resultado = 10 / 0
except ZeroDivisionError:
    print("Erro: Divisão por zero não é permitida.")
finally:
    print("Execução finalizada.")

#List comprehension e Manipulação de Dados
numeros = [1, 2, 3, 4, 5]
quadrados_pares = [x**2 for x in numeros if x % 2 == 0]
print(quadrados_pares)
#generator expression
quadrados_pares_gen = (x**2 for x in numeros if x % 2 == 0)
print(list(quadrados_pares_gen))

#Manipulação de arquivos e geração de contexto
caminho = "exemplo.txt"
with open(caminho, "w", encoding="utf-8") as arquivo:
    arquivo.write("Exemplo de escrita em arquivo.\n")
    arquivo.write("Segunda linha do arquivo.\n")

with open(caminho, "r", encoding="utf-8") as arquivo:
    conteudo = arquivo.read()
    print(conteudo)

#MÓDULOS ESSENCIAIS DA BIBLIOTECA PADRÃO
"""""
os / sys = Interface com o sistema operacional, variáveis de ambiente, argumentos CLI.
pathlib = Manipulação orientada a objetos de caminhos de arquivos e diretórios.
datetime = Manipulação de datas, horas, fusos horários e deltas de tempo.
json = Serialização e desserialização de estruturas de dados em JSON.
re = Expressões regulares para busca, validação e substituição avançada em textos.
typing = Suporte avançado para rotulagem de tipos ( List , Dict , Optional , Union ).
asyncio = Programação assíncrona orientada a eventos usando async / await .
"""
import asyncio
async def requisicao_assicrona(id_task: int):
    await asyncio.sleep(1)
    return f"Tarefa {id_task} concluída."
async def main():
    resultados = await asyncio.gather(
        requisicao_assicrona(1),
        requisicao_assicrona(2),
    )
    print(resultados)

asyncio.run(main())