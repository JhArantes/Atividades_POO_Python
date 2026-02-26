

class animal():

    class gato():
        def __init__(auto, nome, cor):
            auto.nome = nome
            auto.cor = cor

        def mudar_cor(self):
            self.cor = input('cor')

        def adocao(auto):
            auto.nome = input('Qual nome do gato: ')
            auto.cor = input('Qual cor do gato: ')

        def visualizar(auto):
            print(f'O {auto.gato} tem a cor {auto.cor}')


