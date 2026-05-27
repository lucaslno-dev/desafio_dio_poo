from abc import ABC, abstractmethod, abstractclassmethod
from datetime import datetime


class Conta:
    def __init__(self, numero,associado):
        self._saldo = 0
        self._numero = int(numero)
        self._agencia = "0001"
        self._associado = associado
        self._historico = Historico()
    
    @property
    def saldo(self):
        return self._saldo
    
    @classmethod
    def nova_conta(cls, associado, numero):
        return cls(numero, associado)
    
    @property
    def agencia(self):
        return self._agencia

    @property
    def associado(self):
        return self._associado
    
    @property
    def historico(self):
        return self._historico
    
    @property
    def numero(self):
        return self._numero
    
    def sacar(self, valor):
        saldo = self._saldo
        excedeu_saldo = valor > saldo

        if excedeu_saldo:
            print("Erro ao sacar! \n Não possui saldo suficiente.")
        
        elif valor > 0:
            print("Saque realizado!")
            return True
        
        else:
            print("Erro na operação!")

        return False
    
    def depositar(self, valor):
        if valor > 0:
            self._saldo += valor
            print("Deposito realizado!")

        else:
            print("Falha na operação!")
            return False
        
        return True
        
class Associado:
    def __init__(self, endereco):
        self.endereco = endereco
        self.contas = []

    def realizar_transacao(self, conta , transacao):
        transacao.registrar(conta)
    
    def adicionar_conta(self, conta):
        self.contas.append(conta)

class PF(Associado):
    def __init__(self, endereco, nome, data_nascimento, cpf):
        super().__init__(endereco)
        self.nome = nome
        self.data_nascimento = data_nascimento
        self.cpf = cpf

class ContaCorrente(Conta):
    def __init__(self, numero, associado, limite = 1000, limite_saques = 3):
        super().__init__(numero, associado)
        self.limite = limite
        self.limite_saques = limite_saques

    def sacar(self, valor):
        numero_saques = len([transacao for transacao in self.historico.transacoes if transacao["tipo"] == Saque.__name__])

        excedeu_limite = valor >= self.limite
        excedeu_saques = numero_saques >= self.limite_saques

        if excedeu_limite:
            print("O valor é maior do que o permitido")

        elif excedeu_saques:
            print("Seu limite de saques foi excedido")

        else:
            return super().sacar(valor)
        
    def __str__(self):
        return f"""\
                Agência: \t {self.agencia}
                C/C: \t{self.numero}
                Titular: \t{self.associado.nome}"""
    
class Historico:
    def __init__(self):
        self._transacoes = []

    @property
    def transacoes(self):
        return self._transacoes
    
    def adicionar_transacao(self, transacao):
        self._transacoes.append(
            {
                "tipo": transacao.__class__.__name__,
                "valor": transacao.valor,
                "data": datetime.now().strftime("%d-%m-%Y %H:%M:%s"),
            }
        )

class Transacao(ABC):

    @property
    @abstractmethod
    def valor(self):
        pass

    @classmethod
    @abstractmethod
    def registrar(self, conta):
        pass

class Saque(Transacao):
    def __init__(self, valor):
        self._valor = valor

    @property
    def valor(self):
        return self._valor
    
    def registrar(self, conta):
        sucesso_transacao= conta.sacar(self.valor)

        if sucesso_transacao:
            conta.historico.adicionar_transacao(self)

class Deposito(Transacao):
    def __init__(self, valor):
        self._valor = valor

    @property
    def valor(self):
        return self._valor
    
    def registrar(self, conta):
        sucesso_transacao = conta.depositar(self.valor)

        if sucesso_transacao:
            conta.historico.adicionar_transacao(self)

        
