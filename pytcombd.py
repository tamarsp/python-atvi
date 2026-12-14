#Python com banco de dados
"""
Conectar ( connect() retorna um objeto Connection ), Criar Cursor ( conexao.cursor() retorna um objeto Cursor ), Executar Comandos ( cursor.execute() , fetchone() , fetchall() ), Confirmar ou Desfazer ( conexao.commit() ou conexao.rollback() ) e Fechar Recursos ( cursor.close() e conexao.close() ).
"""
import sqlite3 as conector
conexao = conector.connect("./meu_banco.db")
cursor = conexao.cursor()

cursor.execute("SELECT...")
resultados = cursor.fetchall()

conexao.commit()#confirma alterações

cursor.close()
conexao.close()#fecha conexão com o banco de dados

#Hierarquia de Exceções da DB-API 2.0
#error, database
"""
IntegrityError : Violação de integridade (chave estrangeira inexistente ou duplicidade de
chave primária/única).
OperationalError : Falhas operacionais fora do controle do programador (ex.: queda de
conexão ou número incorreto de colunas).
ProgrammingError : Erros de programação (sintaxe SQL inválida, tabela ou coluna
referenciada inexistente).
NotSupportedError : Tentativa de executar operação não suportada pelo SGBD (ex.:
rollback() sem suporte a transações).
"""
"""
INT , INTEGER , TINYINT , SMALLINT , MEDIUMINT ,
BIGINT , INT2 , INT8 - INTEGER - Armazena números inteiros.
CHARACTER(n) , VARCHAR(n) , NCHAR(n) ,
NVARCHAR(n) , TEXT , CLOB - TEXT - Armazena cadeias de caracteres (strings).
REAL , DOUBLE , DOUBLE PRECISION , FLOAT
REAL - Armazena números em ponto flutuante.
NUMERIC , DECIMAL(10,5) , BOOLEAN , DATE , DATETIME - NUMERIC - Datas são gravadas como TEXT ( 'AAAA-MM-DD' ) e booleanos como INTEGER ( 1 para True , 0 para False ).
BLOB (ou sem tipo especificado) - BLOB /
NONE - Armazena os bytes exatamente como foram enviados.
"""
#O comando ALTER TABLE ... ADD adiciona novas colunas ao final da tabela.

