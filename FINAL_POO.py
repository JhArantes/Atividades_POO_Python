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
    def __init__(self, cor, nome):
        self.nome = nome
        self.cor = cor

    def miar(self):
        print('miauuu')


meu_gato = Gato("Pedro", "Branco")
print(meu_gato.miar())
print(meu_gato.nome)


meu_gato.cor = 'Preto'

print(meu_gato.cor)