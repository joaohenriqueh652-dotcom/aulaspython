#entrada > processamento > saida 
# cliente = 'jhonas' #atribuição de uma string a uma variavel do usuario
# cliente = input('digite seu nome:')#entrada de dados do usuario
# print('Ola,' +cliente+'! Bem vindo ao nosso sistema')
# print('Ola,',cliente,'! Bem vindo ao nosso sistema')
# print(f'Ola,{cliente}! Bem vindo ao nosso sistema')
# print('Ola,{}! Bem vindo ao nosso sistema'.format(cliente))
# #saida de dados para o usuario

# cliente= 'jhonas'
# tel_cliente=input('Colocque seu telefone:')
# print('O telefone do cliente {} é {}:'.format(cliente,tel_cliente))

# pet=input('Coloque o nome do seu pet:')
# print('O cliente {}, de telefone {} tem um pet chamado {}'.format(cliente,tel_cliente,pet))

# opcao=''
# while opcao !='3':
#     print('\n===== MENU CLIENTE ===== \n 1 - CADASTRAR CLIENTE \n 2 - Listar cliente \n 3 - Sair ')
#     opcao = input('Escoha uma opção:')
#     match opcao:
#         case '1':
#             nome=input('digite seu nome:')
#             nomePet=input('nome do pet:')
#             telefone=input('seu telefone')
#             print('Nome:{}\nNome pet:{}\nTelefone:{}'.format(nome,nomePet,telefone))
#         case '2':
#             print(nome,nomePet,telefone)
#         case '3':
#             print('\n --- Sair ---')
#         case   _:
#             print('\n ! Opção invalida. Tente novamente.')

#================================================================================================================
# nome=input('Seu nome:')
# curso=input('Seu curso:')
# anoInicio=int(input('Ano de inicio:'))
# nota=float(input('Sua nota:'))

# print(f'Estudante {nome} do curso {curso} está no ano {anoInicio} com nota {nota}')