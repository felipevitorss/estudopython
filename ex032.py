from datetime import date #importa a biblioteca datetime
ano = int(input('Que ano quer analisar? Coloque 0 para analisar o ano atual: ')) #recebe um valor inteiro
if ano == 0: #caso o valor seja igual a zero
    ano = date.today().year #função que mostra a data atualizada
if ano % 4 == 0 and ano % 100 != 0 or ano % 400 == 0: #calcula e confirma se o resto da divisão por 4 é igual a zero, por 100 diferente de 0 ou  por 400 igual a zero
    print(f'O ano {ano} é BISSEXTO!') #mostra o resultado 
else: #caso não atenda aos requisitos do primeiro if
    print(f'O ano {ano} não é BISSEXTO!') #mostra o resultado