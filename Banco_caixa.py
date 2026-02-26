


conta = '0001'
saldo = 2000


def depositar(valor):
    global saldo
    saldo += valor
    print('Seu saldo é ', saldo)


def sacar(valor):
    global saldo
    if valor > saldo:
        print('Saldo insuficiente')
    
    else:
        saldo -= valor
        print('Seu saldo atual é ', saldo)

    
def ver_saldo():
    print(saldo)


def titular():
    print(conta)


sacar(2001)
sacar(1000)
depositar(50)
ver_saldo()


conta = 'Luiz'
saldo = 3000


sacar(20)
depositar(540)

titular()


