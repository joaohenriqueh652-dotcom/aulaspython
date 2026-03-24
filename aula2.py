# # Práticas
# #atribuição de dados
# # produto1 = "Notebook"
# # produto2 = "Iphone 16"
# # preco1 = 5100.5
# # preco2 = 5000
# # idade = 30 
# # codigo = 4056
# # genero = "F"

# # #modelo saida de dados1 
# print('Produtos:' )
# print('O produto',produto1,'custos R$',preco1,"O produto", produto2,"Custa R$",preco2)
# # modelo de saida de dados2 
# print('O produto {} custa R$ {:.2f} O produto {} custa R$ {:.2f}'.format(produto1,preco1,produto2,preco2))
# # modelo de saida de dados3 
# print(f'O produto {produto1} custaR$ {preco1:.2f}. O profuto {produto2} Custa R$ {preco2:.2f}')
# print()
# print('Codigo=', codigo)
# print()
# print(f'Dados de pessoa: genero {genero} e idade {idade}')

# # Operaçoes Aritimeticas


# #DESAFIO
# nome = input('Digite seu nome:')
# idade = int(input('Sua idade:'))
# Endereço = input('Seu endereço:')
# Estado_civil = input('Agora seu estado_civil:')
# escolaridade = input('Sua escolaridade:')
# sala1 = float(input(' seu 1º salario:'))
# sala2 = float(input(' seu 2º salario:'))
# sala3 = float(input(' seu 3º salario:'))

# Salario_medio = (sala1 + sala2 + sala3)/ 3

# #saida de dados
# print(f'Digite seu nome: {nome} Sua idade: {idade} Seu endereço: {Endereço} Agora seu estado_civil: {Estado_civil} Sua escolaridade: {escolaridade} seu 1º salario: {sala1:.2f} seu 2º salario: {sala2:.2f} seu 3º salario: {sala3:.2f} Media salarial: {Salario_medio}')

# # Entrada de dados
# nome = input('Qual seu nome?')
# idade = int(input('Qual sua idade?'))
# altura = float(input('Qual sua altura?'))
# peso = float(input('Qual o seu peso?'))
# #atribuição
# anoAtual = 2026
# nasc = anoAtual - idade
# imc = peso / altura**2
# #saida de dados
# print(f'{nome} tem {idade} anos em {anoAtual},{altura} de altura e peso{peso} kg')
# print(f'o imc do {nome} é de {imc:.2f}')

# TROCO DA COMPRA
# ENTRADA DE DADOS
# precoUnit =float(input('Digite o preço unitario do produto: '))
# qtdeComprada = int(input( 'Quantidade comprada'))
# dinheiroRec =float(input('Valor recebido'))

# #porcessamento
# total_a_pagar =precoUnit*qtdeComprada
# troco = dinheiroRec - total_a_pagar

# # #saida
# print(f' Total a pagar: {total_a_pagar}')
# print(f' Troco= {troco:.2f}')

#Entrada de dados
# nome = input('Nome:')
# valorHora = float(input('Valor por hora:'))
# HorasTrabalhadas = float(input("Horas trbalhadas:"))
# #processamento
# salarioBruto = valorHora*HorasTrabalhadas
# desconto = salarioBruto* 0.1
# salarioLiquido = salarioBruto - desconto
# #saida de dados
# print(f'O pagamento para {nome} deve ser de R$ {salarioBruto:.2f}')
# print(f'O desconto para {nome} deve ser de R$ {desconto:.2f}')
# print(f'O salario liquido para {nome} deve ser de R$ {salarioLiquido:.2f}')