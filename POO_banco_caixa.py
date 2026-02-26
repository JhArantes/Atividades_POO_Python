

class Banco():
    def __init__(self, saldo, titular):
        self.saldo = saldo
        self.titular = titular


    def depositar(self, valor):
        
        self.saldo += valor
        print(f'Você depositou {valor}, seu saldo é {self.saldo}')

    def sacar(self, valor):

        if self.saldo < valor:
            print('Saldo insuficiente!')

        else:
            self.saldo -= valor
            print(f'Você sacou {valor}, seu saldo é {self.saldo}')

    def ver_saldo(self):
            print(f'Seu saldo é de ', self.saldo)
    

conta2 = Banco(38000, 'João')

conta3 = Banco(2000, 'Cleiton')

conta2.depositar(20)
conta2.sacar(20)
conta2.ver_saldo()




conta3.depositar(400)
conta3.ver_saldo()