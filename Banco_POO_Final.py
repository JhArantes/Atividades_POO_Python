

class Banco():
    def __init__(self, conta, agencia, cpf, nome, saldo=0.0, senha='1234'):
        self.conta = conta
        self.agencia =  agencia
        self.cpf = cpf
        self.nome = nome
        self.saldo = saldo
        self.senha = senha

    def getSaldo(self, senha):
        if senha != self.senha:
            raise PermissionError('Senha invalida!! ')
        else:
            return print(self.saldo)


Conta01 =  Banco(100, 12, 333333333, 'João', saldo=4000 )

Conta01.getSaldo('1234')
