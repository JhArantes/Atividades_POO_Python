
gato = {
    'nome' : '',
    'cor' : ''
}

for chave in gato.keys():
    gato[chave] = input('Qual a ' + str(chave) + ' do gato?? ')


print(gato['nome'])
print(gato['cor'])
