# Crie um programa que funcione como uma agenda de aniversários. 
# Utilize um dicionário para armazenar os contatos, onde a chave seja o nome do contato
# e o valor seja um dicionário com as informações do contato (data de nascimento e email).
# O programa deve permitir ao usuário:
# Cadastrar novos contatos (nome, data de nascimento e email);
# Buscar contatos por nome ou data de nascimento;
# Remover contatos por nome ou email;
# Exibir a lista de aniversariantes do dia;
# Exibir a lista de aniversariantes do mês;
# Permita salvar os dados do dicionário em um arquivo json
# Permita carregar (abrir) os dados de um arquivo json

#Criando uma lista para os dados:
dados_aniversario = {}

#Importando:
from datetime import date
import json

#Definindo a data de hoje:
hoje = date.today()
hoje_formatado = hoje.strftime("%d/%m")

#Definindo o mês:
mes_formatado = hoje.strftime("%m")


while True:
    print("1. Cadastrar novos contatos")
    print("2. Buscar contatos por nome")
    print("3. Buscar contatos por data de nascimento")
    print("4. Remover contatos")
    print("5. Listar contatos cadastrados")
    print("6. Aniversariantes do dia")
    print("7. Aniversariantes do mês")
    print("8. Salvar os dados em arquivo json")
    print("9. Carregar um arquivo json")
    print("10. Encerrar programa")
    decisao_inicial = input("Bem-vindo! Qual opção você escolhe? ")
    if decisao_inicial == "1":
        nome_cadastrado = input("Digite aqui o nome da pessoa: ")
        dados_aniversario[nome_cadastrado] = {}
        aniversario_cadastrado = input("Digite aqui a data de aniversário (dia e mês): ")
        dados_aniversario[nome_cadastrado]["Aniversário"] = aniversario_cadastrado
        email_cadastrado = input("Digite aqui o e-mail da pessoa: ")
        dados_aniversario[nome_cadastrado]["e-mail"] = email_cadastrado
    elif decisao_inicial == "2" and len(dados_aniversario) == 0:
            print("Ação indisponível! Ainda não há dados!")
    elif decisao_inicial == "2":
         busca_nome_usuario = input("Digite o nome de quem procura: ")
         if busca_nome_usuario in dados_aniversario:
              print(f'Aqui estão as informações para o nome {busca_nome_usuario}:')
              print(dados_aniversario[busca_nome_usuario])
    elif decisao_inicial == "3":
         busca_aniversario_usuario = input("Digite aqui a data de aniversário de quem procura: ")
         for chave,valor in dados_aniversario.items():
              if valor["Aniversário"] == busca_aniversario_usuario:
                   print(f'Aqui estão as informações para a data informada:')
                   print(chave, valor)
              else:
                   print("Nenhum contato cadastrado foi encontrado!")
    elif decisao_inicial == "4" and len(dados_aniversario) == 0:
         print("Ação indisponível! Ainda não há dados!")
    elif decisao_inicial == "4":
         remover_contatos = input("Digite o nome do contato que deseja remover: ")
         if remover_contatos in dados_aniversario:
              print("Aqui estão os dados do contato que deseja remover: ")
              print(dados_aniversario[remover_contatos])
              confirmacao_remocao = input(f'Confirma a remoção de {remover_contatos}? Digite Sim ou Não ')
              if confirmacao_remocao == "Sim":
                   dados_aniversario.pop(remover_contatos)
                   print("Contato removido com sucesso!")
              else:
                   print("Nenhum usuário removido")
    elif decisao_inicial == "5" and len(dados_aniversario) == 0:
         print("Ação indisponível! Nenhum usuário cadastrado.")
    elif decisao_inicial == "5":
         print("Aqui estão os contatos cadastrados:")
         print(*dados_aniversario.items(), sep="\n")
    elif decisao_inicial == "6" and len(dados_aniversario) == 0:
         print("Ação indisponível! Nenhum usuário cadastrado.")
    elif decisao_inicial == "6":
         aniversariantes = False
         print("Aqui estão os aniversariantes do dia:")
         for chave,valor in dados_aniversario.items():
              if valor["Aniversário"] == hoje_formatado:
                   print(chave, valor)
                   aniversariantes = True
         if aniversariantes == False:
              print("Nenhum aniversariante foi encontrado!")
    elif decisao_inicial == "7" and len(dados_aniversario) == 0:
         print("Ação indisponível! Nenhum usuário cadastrado")
    elif decisao_inicial == "7":
         aniversariantes = False
         print("Aqui estão os aniversariantes do mês:")
         for chave,valor in dados_aniversario.items():
              if valor["Aniversário"].split("/")[1] == mes_formatado:
                   print(chave, valor)
                   aniversariantes = True
         if aniversariantes == False:
               print("Nenhum contato faz aniversário nesse mês!")
    elif decisao_inicial == "8" and len(dados_aniversario) == 0:
         print("Não há dados para serem salvos!")
    elif decisao_inicial == "8":
         confirmacao_salvar = input("Você tem certeza que deseja salvar o arquivo? Digite Sim ou Não ")
         if confirmacao_salvar == "Sim":
              with open("exercicios_dicionarios/dados_aniversarios.json", "w") as f:
               f.write(json.dumps(dados_aniversario))
               print("Sucesso! Os dados foram salvos em um arquivo json.")
         else:
              print("Nenhum arquivo foi salvo!")
    elif decisao_inicial == "9":
         decisao_abrir = input("Deseja realmente carregar este arquivo json? Digite Sim ou Não. ")
         if decisao_abrir == "Sim":
              with open("exercicios_dicionarios/dados_aniversarios.json") as f:
               dados_aniversario = json.loads(f.read())
               print("Arquivo json carregado com sucesso!")
         else:
              print("Nenhum arquivo foi carregado!")
    elif decisao_inicial == "10":
         print("O Programa foi encerrado com sucesso!")
         break
    else:
         print("Opção não disponível! Por favor, confira as opções do Menu.")              