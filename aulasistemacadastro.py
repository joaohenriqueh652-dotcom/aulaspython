# nome_client=''
# telefone_cliente=''
# cliente_cadastro=False

# opcao =''

# while opcao !='0':
#     print('\n===== MENU CLIENTE ===== \n 1 - CADASTRAR CLIENTE \n 2 - Listar cliente \n 3 - Editar cliente \n 4 - Excluir cliente \n 0 - Sair ')

#     opcao = input('Escoha uma opção:')

#     if opcao =='1':
#         print('\n --- Cadastro do Cliente ---')
#         nome_client=input('Digite o nome do cliente:')
#         telefone_cliente=input('Digite o telefone:')
#         pet=input('Digite o nome do pet:')
#         email_cliente =input('Digite o seu e_mail:')
#         endereco_cliente=input('Digite o endereço do cliente:')
#         cliente_cadastro= True
#         print('cliente cadastrado com sucesso!')
#     elif opcao =='2':
#         print('\n --- Listar cliente ---')
#         if cliente_cadastro==True:
#             print('nome:{}\ntelefone:{}\npet:{}e_mail:{}\nedereço:{}'.format(nome_client,telefone_cliente,pet,email_cliente,endereco_cliente))
#         else:
#             print('Cliente nao cadastrado')
#     elif opcao =='3':
#         print('\n --- Editar cliente ---')
#         if cliente_cadastro==True:
#             print('Cliente atual:\nNome:{}\nTelefone:{}\nPet:{}\nendereço:{}\ne_mail:{}'.format(nome_client,telefone_cliente,pet,endereco_cliente,email_cliente))
#             novo_nome=input('Novo nome (pressione Enter para manter):')
#             novo_tel=input('Novo telefone (pressione Enter para manter):')
#             novo_pet=input('Novo pet(pressione Enter para manter):')
#             novo__email=input('Novo e_mail (pressione enter para manter).')
#             novo_ender=input('Novo endereço (pressione enter para manter).')
#             if novo_nome !='':
#                 nome_client=novo_nome
#             if novo_tel !='':
#                 telefone_cliente=novo_tel 
#             if novo_pet !='':
#                 pet=novo_pet
#             if novo__email !='':
#                 email_cliente=novo__email
#             if novo_ender !='':
#                 endereco_cliente=novo_ender
#                 print('Cliente atualizado com sucesso!')
#         else:
#             print('Nao ha cliente para editar. Cadastre primeiro.')
#     elif opcao =='4':
#         if cliente_cadastro==True:
#            confimer=input('Voce deseja excluir esse cliente? (s/n):').strip().upper()[0]
#         if confimer =='s':
#              nome_client =''
#              telefone_cliente=''
#              pet=''
#              endereco_cliente=''
#              email_cliente= ''
#              cliente_cadastro=False
#              print('\n --- Cliente excluido com sucesso ---')
#         else:
#             print('Cliente nao excluido')
#     elif opcao =='0':
#         print('\n --- Encerrando o atendimento---')
#     else:
#         print('\n ! Opção invalida. Tente novamente.')