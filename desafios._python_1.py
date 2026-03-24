'''1 - “Bilheteiro do Aquapark” — preço dinâmico por idade 
Inspiração: classificação via if/elif/else, saída formatada. 
Contexto: você programa a catraca do parque aquático.
Desafio: dado idade e preço base do ingresso, aplique regras:

< 12 → paga 50% do preço base
12–59 → paga 100%
>= 60 → paga 70%
Exiba o valor final com 2 casas.

Passo a passo

Ler preco_base (float) e idade (int).
Usar if/elif/else para calcular valor.
Exibir f"Total: R$ {valor:.2f}"
'''
#digite seu código aqui
# while True:
#     preco_base=float(input('Preço base do ingresso: R$'))
#     idade=int(input('Idade:'))

#     if idade <12:
#         valor=preco_base*0.5
#     elif idade <=59:
#         valor=preco_base
#     else:
#         valor=preco_base*0.7
#     print(f'Total: R${valor:.2f} ')
#     resposta=input('deseja coninuar? (s/n):').lower()[0]
#     if resposta !='s':
#         break
    


#****************************************
'''2 - “Barista Bytes” — tamanhos de café (10 x🪙🐍moedas Python)
Inspiração: entrada de str + decisão, formatação de moeda. 
Contexto: cafeteria digital.
Desafio: ler tamanho ("P", "M", "G") e cobrar: P=8.00, M=10.00, G=12.00. Mensagem de erro para outro valor.

Passo a passo

Ler tamanho (str) e normalizar com .upper() (opcional).
if para definir preco.
Exibir "Café {tamanho}: R$ {preco:.2f}".'''

#digite seu código aqui
# while True:
#     print('Cafe nos tamanhos P,M,G')
#     tamanho_cafe=input('Escolha o tamanho:').upper().strip()

#     if tamanho_cafe=='P':
#         preco=8.00
#     elif tamanho_cafe=='M':
#         preco=10.00
#     elif tamanho_cafe=='G':
#         preco=12.00
#     else:
#         print('Nao temos esse tamanho')
#         exit()
#     print(f'Cafe {tamanho_cafe}: R$ {preco:.2f}')
#     resposta=input('deseja coninuar? (s/n):').lower()[0]
#     if resposta !='s':
#         break

#****************************************

'''3 - “Termômetro da Praça” — sensação térmica simples (10 x🪙🐍moedas Python)
Inspiração: condicionais em faixas + float. 
Contexto: painel da praça.
Desafio: ler temperatura (°C). Classificar: <18 "Frio", 18–30 "Agradável", >30 "Calor". 
Passo a passo

Ler temp (float).
Decidir com if/elif/else.
Exibir f"{temp:.1f}°C → {rotulo}".'''

#digite seu código aqui
# while True:
#     temp=float(input('Qual temperatura:'))
#     if temp<18:
#         rotulo='Frio'
#     elif temp<=30:
#         rotulo='Agradavel'
#     else:
#         rotulo='Calor'
#     print(f'{temp:.1f}°C {rotulo}')
#     resposta=input('deseja coninuar? (s/n):').lower()[0]
#     if resposta !='s':
#         break

#****************************************

'''4 - “Delivery Turbo” — frete por distância e cupom (10 x🪙🐍moedas Python)
Inspiração: preço da passagem por limiar; soma e desconto. 
Contexto: app de entrega.
Desafio: ler valor_pedido e distância. Regras de frete:

dist <= 3: R$ 5.00
dist < 10: R$ 8.00
caso contrário: R$ 12.00
Se valor_pedido >= 100, frete = 0. Mostrar total = pedido + frete.

Passo a passo

Ler valor_pedido (float) e dist (float).
Calcular frete com if/elif/else.
Se valor_pedido >= 100, sobrescrever frete = 0.
Exibir frete e total.'''

#digite seu código aqui
# while True:
#     valor_pedido=float(input('Qual o valor R$: '))
#     dist=float(input('Qual a distancia (km):'))

#     if dist <=3:
#         frete= 5.00
#         total=valor_pedido+frete
#     elif dist <10:
#         frete= 8.00
#         total=valor_pedido+frete
#     else:
#         frete=12
#         total= valor_pedido+frete
#     if valor_pedido>=100:
#         frete=0
#         total=frete+valor_pedido
#     print(f'Valor frete: {frete:.2f}\ntotal da: {total:.2f}')
#     resposta=input('deseja coninuar? (s/n):').lower()[0]
#     if resposta !='s':
#         break

#****************************************
'''5 - “Quitanda Inteligente” — desconto por peso (10 x🪙🐍moedas Python)
Inspiração: troco/soma; percentuais. 
Contexto: banca de frutas.
Desafio: ler peso_kg e preco_por_kg. Se peso_kg > 10, desconto 5% no total; senão, sem desconto.
Passo a passo

total = peso_kg * preco_por_kg.
Se peso_kg > 10: total *= 0.95.
Exibir total com 2 casas.'''

#digite seu código aqui
# while True:
#     peso_kg=float(input('Qual o peso:'))
#     preco_por_kg=float(input('Qual o preço por quilo: '))

#     total=peso_kg*preco_por_kg

#     if peso_kg>10:
#         total *=0.95

#     print(f'Total a pagar : {total:.2f}')

#     resposta=input('deseja coninuar? (s/n):').lower()[0]
#     if resposta !='s':
#         break
#****************************************



# valor_pedido=float(input('Qual o valor R$: '))
# dist=float(input('Qual a distancia:'))

# if dist <=3:
#     frete= 5.00
# elif dist <10:
#     frete= 8.00
# else:
#     frete=12
# if valor_pedido==100:
#     frete=0
# total=valor_pedido+frete
# print(f'Valor frete:{frete:.2f}\ntotal da: {total:.2f}')