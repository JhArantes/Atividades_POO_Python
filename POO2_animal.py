class Animal:
    def __init__(self, nome, cor):
        self.__nome = nome
        self.__cor = cor

    @property
    def cor(self):
        return self.__cor
    
    @property
    def nome(self):
        return self.__nome  
    
    @cor.setter
    def cor(self, color):
        self.__cor = color 

    @nome.setter
    def nome(self, name):
        self.__nome = name


class Gato(Animal):
    def __init__(self, nome, cor):
        self.cor = cor
        self.nome = nome
    
    def miar(self):
        print('Miaauuu')



gatao = Gato('Carlos', 'marrom')

print(gatao.cor)


gatao.nome = 'MACACOOO'

print(gatao.nome)