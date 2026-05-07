from datetime import date #importa a biblioteca datetime
ano_nasc = int(input('Qual ano você nasceu? ')) #recebe um valor inteiro
ano_atual = date.today().year #recebe o ano atual
idade = ano_atual - ano_nasc #calcula a idade

if idade <= 9: #caso a idade seja igual ou inferior a 9
    print(f'A sua idade é {idade} você pertence a categoria MIRIM') #mostra o resultado
elif idade > 9 and idade <= 14: #caso a idade esteja entre 10 e 14
    print(f'A sua idade é {idade} você pertence a categoria INFANTIL') #mostra o resultado
elif idade > 14 and idade <= 19: #caso a idade esteja entre 15 e 19
    print(f'A sua idade é {idade} você pertence a categoria JÚNIOR') #mostra o resultado
elif idade >= 20 and idade <= 24: #caso a idade esteja entre 20 e 24
    print(f'A sua idade é {idade} você pertence a categoria SÊNIOR') #mostra o resultado
else: 
    idade > 24 #caso a idade seja maior que 24
    print(f'A sua idade é {idade} você pertence a categoria MASTER') #mostra o resultado