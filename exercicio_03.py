#Pedindo o número N de linhas:
N_linhas = int(input("Informe a quantidade de linhas: "))

#Fazendo o dicionário com palavras em ingês e portugês:
dicionario_ingles = {}

contador = 0

while contador < N_linhas:
    palavras_ingles = input("Digite aqui a palavra em inglês: ")
    palavras_portugues = input("Digite aqui a palavra em português: ")
    dicionario_ingles[palavras_ingles] = palavras_portugues
    contador += 1
frase_completa = input("Digite a frase completa: ")
for palavra in frase_completa.split():
    print(dicionario_ingles[palavra])
