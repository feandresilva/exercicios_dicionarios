# Crie um dicionário contendo os meses do ano e a quantidade de dias de cada mês.
# Em seguida, faça um programa que peça ao usuário para escolher um mês e, com base nessa escolha, 
# mostre na tela a quantidade de dias do mês informado.

#Criando um dicionário contendo os meses do ano:
meses = {"Janeiro": 31, "Fevereiro": 28, "Março": 31, "Abril": 30, "Maio": 31, "Junho": 30, "Julho": 31, "Agosto": 31, "Setembro": 30, "Outubro": 31, "Novembro": 30, "Dezembro": 31}

#Perguntando ao usuário o mês:
escolha_usuario = input("Escreva o mês que deseja escolher: ")

print(f'O mês escolhido foi {escolha_usuario}, que possui {meses[escolha_usuario]} dias')