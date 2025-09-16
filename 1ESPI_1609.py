'''
dic = {
    'chave' : 'valor',
    'nova_chave' : 'novo_valor'
}

print(dic['chave'])
# print(dic['valor']) - dá erro
print(dic['nova_chave'])
# print(dic['novo_valor']) - dá erro

dic['outra chave'] = 'outro valor'
dic['chave'] = 'coisa'
print(dic)

resposta = input("Diga oi ou tchau:")

if resposta == 'oi':
    print('olá')
else:
    print('flw')
'''

'''
def forca_opcao(msg, poligono, erro):
    resposta = input(msg)
    while not resposta in poligono:
        print(erro)
        resposta = input(msg)
    return resposta

poligonos = {'3': 'Triângulo', '4': 'Quadrado', '5': 'Pentágono', '6': 'Hexágono'}
lados = forca_opcao('Diga a quantidade de lados: ', poligonos, 'Lado não identificado')

print(poligonos[lados])
'''

'''
import random
saudacoes = {
    'oi' : ['olá', 'eai', 'salve', 'opa'],
    'tchau' : ['flw', 'énois DOG', 'tmj', 'até']
}
resposta = input("Diga oi ou tchau: ")
print(random.choice(saudacoes[resposta]))
'''

'''
emoji = {
    ':)': '😊',
    ':-(': '😡',
    'B-)': '😎',
    '<3': '❤️'
}

frase = ("Eu to muito feliz :) e eu amo você <3")
for key in emoji.keys():
    if key in frase:
        frase = frase.replace(key, emoji[key])
print(frase)
'''

'''
extenso = {
    ' ' : '',
    'zero' : '0',
    'um' : '1',
    'dois' : '2',
    'três' : '3',
    'quatro' : '4',
    'cinco' : '5',
    'seis' : '6',
    'sete' : '7',
    'oito' : '8',
    'nove' : '9'
}


telefone = input('Qual seu número de celular?\n-> ')

for numero in extenso.keys():
    if numero in telefone:
        telefone = telefone.replace(numero, extenso[numero])
print(telefone)
'''

frase = "Olha o sapo dentro do saco. O saco com o sapo dentro. O sapo batendo papo e o papo soltando o vento."

for char in ',.!?:;':
    frase = frase.replace(char, '')
print(frase)

frase = frase.lower()
print(frase)

palavras = frase.split(' ')
print(palavras)

contagem = {}
'''for palavra in palavras:
    contagem[palavra] = 0
for palavra in palavras:
    contagem[palavra] += 1'''

for palavra in palavras:
    if palavra not in contagem.keys():
        contagem[palavra] = 1
    else:
        contagem[palavra] += 1




'''for palavra in palavras:
    if contagem[palavra]:
        contagem[palavra] = contagem[palavra] + 1
    else:
        contagem[palavra] = 1'''

print(contagem)



'''    dic['outra chave'] = 'outro valor'
    dic['chave'] = 'coisa'
    print(dic)'''