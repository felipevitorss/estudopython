from datetime import date
ano_nasc = int(input('Qual ano você nasceu? '))
ano_atual = date.today().year
idade = ano_atual - ano_nasc

if idade <= 9:
    print(f'A sua idade é {idade} você pertence a categoria MIRIM')
elif idade > 9 and idade <= 14:
    print(f'A sua idade é {idade} você pertence a categoria INFANTIL')
elif idade > 14 and idade <= 19:
    print(f'A sua idade é {idade} você pertence a categoria JÚNIOR')
elif idade >= 20 and idade <= 24:
    print(f'A sua idade é {idade} você pertence a categoria SÊNIOR')
else:
    idade > 24
    print(f'A sua idade é {idade} você pertence a categoria MASTER')