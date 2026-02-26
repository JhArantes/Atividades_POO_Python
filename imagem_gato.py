import matplotlib.pyplot as plt 
import matplotlib.image as mpimg

class Gato:
    def __init__(self, nome, cor, caminhoFoto=""):
        self.nome = nome
        self.cor = cor
        self.caminhoFoto = caminhoFoto

    def mostrar_foto(self):
        try:
            # mpimg.imread (com 'm') e usando o atributo correto
            foto = mpimg.imread(self.caminhoFoto)
            plt.imshow(foto)
            plt.axis('off') # Esconde as coordenadas do gráfico
            plt.title(f"Gato: {self.nome} ({self.cor})")
            plt.show()
        except FileNotFoundError:
            print(f"Erro: O arquivo no caminho '{self.caminhoFoto}' não foi encontrado.")
        except Exception as e:
            print(f"Ocorreu um erro: {e}")

# Note o 'r' antes da string para evitar erro de barras no Windows
frajola = Gato('Pedro', 'preto', r"C:\Users\labsfiap\Downloads\images.jpg")
frajola.mostrar_foto()



