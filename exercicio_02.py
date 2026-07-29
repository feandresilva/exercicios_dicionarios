# Dado a lista ["python", "java", "python", "c", "java", "python"], 
# crie um dicionário que conta a frequência de cada palavra.

#Criando a lista do enunciado:
lista_exercicio = ["python", "java", "python", "c", "java", "python"]

#Criando dicionário para os elementos da lista:
dicionario = {"python": 0, "java": 0, "c": 0}

#Contando com for:
for nome in lista_exercicio:
    if nome in dicionario:
        dicionario[nome] += 1
print(dicionario)