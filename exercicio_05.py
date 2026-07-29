# Especificação   Código  Preço
# Cachorro Quente 100     R$ 1,20
# Bauru Simples   101     R$ 1,30
# Bauru com ovo   102     R$ 1,50
# Hambúrguer      103     R$ 1,20
# Cheeseburguer   104     R$ 1,30
# Refrigerante    105     R$ 1,00

# Faça um programa que leia o código dos itens pedidos e as quantidades desejadas. 
# Calcule e mostre o valor a ser pago por item (preço * quantidade) e o total geral do pedido. 
# Considere que o cliente deve informar quando o pedido deve ser encerrado.
# Utilize um dicionário cardapio onde a chave é o código do item e o valor é o preço do item.

#Criando um dicionário para o código do item e o preço do item:
cardapio = {100: 1.20, 101: 1.30, 102: 1.50, 103: 1.20, 104: 1.30, 105: 1.00}

#Continuando com o programa:
continuar = "Sim"

#Lista de valor por item:
valor_por_item = []

while continuar == "Sim":
    pedido_cliente = int(input("Digite o código do produto que deseja comprar: "))
    quantidade_pedido = int(input("Digite a quantidade do produto: "))
    valor_atual = quantidade_pedido * cardapio[pedido_cliente]
    valor_por_item.append(valor_atual)
    print(f'O valor para o item é de R${valor_atual}')
    continuar = input("Deseja continuar? Sim ou Não: ")
print(f'O valor total é de R${sum(valor_por_item)}')
    
