#classe
"""class Pessoa:
    #atributo de classe
    especie = 'Homo sapiens'
    def __init__(self, nome: str, idade: int):
        #atributos de instancia
        self.nome = nome
        self.idade = idade

    def apresentar(self):
        return f"Olá, meu nome é {self.nome} e tenho {self.idade} anos."

    #instanciação
    p1 = Pessoa("Alice", 30) # type: ignore
    print(p1.apresentar())"""

#ENCAPSULAMENTO E PROPRIEDADES (@PROPERTY)
class ContaBancaria:
    def __init__(self, titular: str, saldo_inicial: float):
        self.titular = titular
        self._saldo = saldo_inicial

    @property
    def saldo(self) -> float:
        return self._saldo

    @saldo.setter
    def saldo(self, valor: float):
        if valor < 0:
            raise ValueError("O saldo não pode ser negativo.")
        self._saldo = valor

conta = ContaBancaria("João", 1000.0)
conta.saldo = 1500.0
print(conta.saldo)

#TIPOS DE MÉTODOS: INSTÂNCIA, CLASSE E ESTÁTICO
class Data:
    def __init__(self, dia: int, mes: int, ano: int):
        self.dia = dia
        self.mes = mes
        self.ano = ano
    @classmethod
    def de_string(cls, data_str: str):
        dia, mes, ano = map(int, data_str.split('/'))
        return cls(dia, mes, ano)
    @staticmethod
    def e_ano_bissexto(ano: int) -> bool:
        return ano % 4 == 0 and (ano % 100 != 0 or ano % 400 == 0)
d1 = Data.de_string("01/01/2026")
print(Data.e_ano_bissexto(2026))  # True

#HERANÇA, POLIMORFISMO E MRO (METHOD RESOLUTION ORDER)
class Animal:
    def fazer_som(self) -> str:
       return "Fazer som de animal"

class Cachorro(Animal):
    def fazer_som(self) -> str:
        return "Au Au"

class Gato(Animal):
    def fazer_som(self) -> str:
        return "Miau"

#Polimorfismo exemplo
animais = [Cachorro(), Gato()]
for a in animais:
    print(a.fazer_som())
#herança multipla e super
class A:
    def falar(self): print("A fala")

class B(A):
    def falar(self): print("B fala"); super().falar()

class C(A):
    def falar (self): print("C fala"); super().falar()

class D(B, C):
    def falar(self): super().falar()
#MRO de D: D -> B -> C -> A -> object
print(D.__mro__)

#CLASSES ABSTRATAS E INTERFACES (ABC)
from abc import ABC, abstractmethod

"""class Pagamentos(ABC):
    @abstractmethod
    def processar(self, valor: float):
        pass

    class PagamentosPix(Pagamentos):
        def processar(self, valor: float) -> bool:
            print(f"Processando pix de R${valor:.2f}")
            return True

pix = PagamentosPix()
pix.processar(250.00)"""

#COMPOSIÇÃO VS. HERANÇA & DATA CLASSES

from dataclasses import dataclass
@dataclass
class Endereco:
    rua: str
    cidade: str
    cep: str

@dataclass
class Cliente:
    nome: str
    email: str
    endereco: Endereco

end = Endereco("Rua A", "Cidade B", "12345-678")
cli = Cliente("João", "joao@email.com", end)
print(cli)
