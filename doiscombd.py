import sqlite3 as conector

try:
    conexao = conector.connect("./meu_banco.db")
    cursor = conexao.cursor()

    comando_pessoa = """ CREATE TABLE Pessoa (
    cpf INTEGER NOT NULL, 
    nome TEXT NOT NULL,
    nascimento DATE NOT NULL,
    oculos BOOLEAN NOT NULL,
    PRIMARY KEY (cpf)
    );"""
    cursor.execute(comando_pessoa)

    comando_marca = """ CREATE TABLE Marca (
    id INTEGER NOT NULL,
    nome TEXT NOT NULL,
    sigla CHARACTER(2) NOT NULL,
    PRIMARY KEY (id) 
    );"""
    cursor.execute(comando_marca)

    comando_veiculo = '''CREATE TABLE Veiculo (
    placa CHARACTER(7) NOT NULL,
    ano INTEGER NOT NULL,
    cor TEXT NOT NULL,
    proprietario INTEGER NOT NULL,
    marca INTEGER NOT NULL,
    PRIMARY KEY (placa),
    FOREIGN KEY(proprietario) REFERENCES Pessoa(cpf),
    FOREIGN KEY(marca) REFERENCES Marca(id)
    );'''
    cursor.execute(comando_veiculo)

    conexao.commit()
except conector.DatabaseError as err:
    print("Erro de banco de dados:", err)
finally:
    if conexao:
        cursor.close()
        conexao.close()

"""
import sqlite3 as conector
conexao = conector.connect("./meu_banco.db")
cursor = conexao.cursor()
# Adicionando coluna ao final da tabela
cursor.execute('''ALTER TABLE Veiculo ADD motor REAL;''')
# Removendo e recriando a tabela para reordenar a coluna 'motor'
cursor.execute('''DROP TABLE Veiculo;''')
cursor.execute('''CREATE TABLE Veiculo (
placa CHARACTER(7) NOT NULL,
ano INTEGER NOT NULL,
cor TEXT NOT NULL,
motor REAL NOT NULL,
proprietario INTEGER NOT NULL,
marca INTEGER NOT NULL,
PRIMARY KEY (placa),
FOREIGN KEY(proprietario) REFERENCES Pessoa(cpf),
FOREIGN KEY(marca) REFERENCES Marca(id)
);''')
conexao.commit()
cursor.close()
conexao.close()
"""
#classes e modelo de inserçao de dados(INSERT INTO)

class Pessoa:
    def __init__(self, cpf, nome, data_nascimento, usa_oculos):
        self.cpf = cpf
        self.nome = nome
        self.data_nascimento = data_nascimento
        self.usa_oculos = usa_oculos

class MArca:
    def __init__(self, id, nome, sigla):
        self.id = id
        self.nome = nome
        self.sigla = sigla

class Veiculo:
    def __init__(self, placa, ano, cor, motor, proprietario, marca):
        self.placa = placa
        self.ano = ano
        self.cor = cor
        self.motor = motor
        self.proprietario = proprietario
        self.marca = marca

#Inserçao direta, com demilitador, posicional(?) e nomeado(:param)
"""
import sqlite3 as conector
from modelo import Pessoa, Marca, Veiculo
conexao = conector.connect("./meu_banco.db")
conexao.execute("PRAGMA foreign_keys = on")
cursor = conexao.cursor()
# 1. Inserção direta (estática)
cursor.execute('''INSERT INTO Pessoa (cpf, nome, nascimento, oculos)
VALUES (12345678900, 'João', '2000-01-31', 1);''')
# 2. Inserção com query dinâmica posicional (?) e tupla
pessoa1 = Pessoa(10000000099, 'Maria', '1990-01-31', False)
comando_pos = '''INSERT INTO Pessoa (cpf, nome, nascimento, oculos) VALUES (?, ?,
?, ?);'''
cursor.execute(comando_pos, (pessoa1.cpf, pessoa1.nome, pessoa1.data_nascimento,
pessoa1.usa_oculos))
# 3. Inserção com parâmetros nomeados (:param) e vars()
# Quando todos os atributos são informados na ordem da tabela, pode-se omitir o
nome das colunas
pessoa2 = Pessoa(30000000099, 'Silva', '1990-03-30', True)
comando_nom = '''INSERT INTO Pessoa VALUES (:cpf, :nome, :data_nascimento,
:usa_oculos);'''
cursor.execute(comando_nom, vars(pessoa2))
# 4. Recuperando ID autoincrementado com cursor.lastrowid e inserindo registros
relacionados
comando_marca = '''INSERT INTO Marca (nome, sigla) VALUES (:nome, :sigla);'''
marca1 = Marca(1, "Marca A", "MA")
cursor.execute(comando_marca, vars(marca1))
marca1.id = cursor.lastrowid
comando_veiculo = '''INSERT INTO Veiculo VALUES (:placa, :ano, :cor, :motor,
:proprietario, :marca);'''
veiculo1 = Veiculo("AAA0001", 2001, "Prata", 1.0, 10000000099, marca1.id)
cursor.execute(comando_veiculo, vars(veiculo1))
conexao.commit()
cursor.close()
conexao.close()
"""   

#Inserçao em lote com execute,any() Para inserir múltiplas tuplas de uma só vez a partir de uma lista,
"""
produtos = [('Notebook', 2999.99, 10), ('Smartphone', 1999.99, 20)]
cursor.executemany('INSERT INTO Produtos (nome, preco, estoque) VALUES (?, ?, ?)', produtos)
conexao.commit()
"""
#Atualização ( UPDATE ) e Remoção ( DELETE )

"""
import sqlite3 as conector
conexao = conector.connect("./meu_banco.db")
conexao.execute("PRAGMA foreign_keys = on")
cursor = conexao.cursor()
# Atualização sem WHERE (altera todos os registros)
cursor.execute('''UPDATE Pessoa SET oculos = 1;''')
# Atualização com delimitador posicional (?) — lembre-se da vírgula em tuplas de 1
elemento
cursor.execute('''UPDATE Pessoa SET oculos = ? WHERE cpf = 30000000099;''',
(False,))
# Atualização com argumentos nomeados (:param)
cursor.execute('''UPDATE Pessoa SET oculos = :usa_oculos WHERE cpf = :cpf;''',
{"usa_oculos": False, "cpf": 20000000099})
# Remoção de registro específico (só funciona se não houver veículos vinculados a
este CPF)
cursor.execute('''DELETE FROM Pessoa WHERE cpf = 12345678900;''')
conexao.commit()
cursor.close()
conexao.close()
"""

#Recuperação de Dados ( SELECT ), Conversores e JOIN

"""


"""


