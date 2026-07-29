# Crie um programa que receba os dados de N alunos e, a cada aluno cadastrado, 
# pergunte se o usuário deseja continuar ou não.  
# Para cada aluno digitado, armazene os seguintes dados em um dicionário:
# - nº da matrícula
# - nome completo
# - curso
# - turma
# - notas (deve ser uma lista contendo 4 notas)
# Para cada aluno, calcule a média final das notas e adicione esse valor ao dicionário.  
# Além disso, para cada aluno adicione a chave "situação" ao dicionário, 
# que será "aprovado" se a média final for maior ou igual a 6, ou "reprovado" caso contrário.

# No fim, mostre o ranking final dos alunos da maior média para a menor, 
# exibindo primeiro os aprovados (separados dos reprovados).

#Criando a lista para os alunos:
lista_alunos = []

continuar = "Sim"

#Recebendo os dados dos alunos:
while continuar == "Sim":
    dados_alunos = {}
    numero_matricula = int(input("Digite o número da matrícula do aluno: "))
    dados_alunos["Nº da matrícula"] = numero_matricula
    nome_aluno = input("Digite aqui o nome completo do aluno: ")
    dados_alunos["Nome completo"] = nome_aluno
    curso_aluno = input("Digite aqui o curso do aluno: ")
    dados_alunos["Curso"] = curso_aluno
    turma_aluno = input("Digite aqui a turma do aluno: ")
    dados_alunos["Turma"] = turma_aluno
    dados_alunos["Notas"] = []
    notas1_alunos = float(input("Digite aqui a primeira nota do aluno: "))
    dados_alunos["Notas"].append() = notas1_alunos
    notas2_alunos = float(input("Digite aqui a segunda nota do aluno: "))
    dados_alunos["Notas"].append() = notas2_alunos
    notas3_alunos = float(input("Digite aqui a terceira nota do aluno: "))
    dados_alunos["Notas"].append() = notas3_alunos
    notas4_alunos = float(input("Digite aqui a quarta nota do aluno: "))
    dados_alunos["Notas"].append() = notas4_alunos
    lista_alunos.append(dados_alunos) 
    continuar = input("Deseja continuar? Digite Sim ou Não: ")

for aluno in lista_alunos:
    media = sum(aluno["Notas"]) / len(aluno["Notas"])
    aluno["Média"] = media

for aluno in lista_alunos:
    if aluno["Média"] >= 6:
        aluno["Situação"] = "Aprovado"
    else:
        aluno["Situação"] = "Reprovado"  

lista_ordenada = sorted(lista_alunos, key=lambda d: d["Média"], reverse=True)

for aluno in lista_ordenada:
    print(aluno)