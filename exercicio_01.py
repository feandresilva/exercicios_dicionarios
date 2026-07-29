# Crie um programa que receba do usuário os seguintes dados:
# - nome
# - cpf
# - telefone
# - rg
# - endereço
# - estado civil
# - data de nascimento
# Então, crie um dicionário e armazene nele as chaves e valores correspondentes. 
# Exiba ao final os dados do dicionário formatados.

#Recebendo do usuário os dados:
nome_usuario = input("Digite aqui o seu nome: ")

cpf_usuario = input("Digite aqui o seu CPF: ")

telefone_usuario = input("Digite aqui o seu telefone: ")

rg_usuario = input("Digite aqui o seu RG: ")

endereco_usuario = input("Digite aqui seu endereço: ")

estado_civil_usuario = input("Digite aqui seu estado civil: ")

data_nascimento_usuario = input("Digite aqui a data do seu nascimento: ")

#Criando dicionário para armazenar as informações:
dicionario_usuario = {
    "Nome": nome_usuario,
    "CPF": cpf_usuario,
    "Telefone" : telefone_usuario,
    "RG" : rg_usuario,
    "Endereço" : endereco_usuario,
    "Estado Civil" :  estado_civil_usuario,
    "Data de Nascimento" : data_nascimento_usuario
}

for chave in dicionario_usuario:
    print(f'{chave}: {dicionario_usuario[chave]}')