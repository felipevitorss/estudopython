from datetime import date
ano = int(input('Qual ano você nasceu? '))

alistar = date.today().year
idade = alistar - ano 

if alistar - ano < 18:
    menor = 18 - idade
    print(f'Você tem {idade} anos, ainda não pode se alistar, ainda faltam {menor} anos')
elif alistar - ano == 18:
    print(f'Você já pode se alistar, pois você tem {idade} anos')
elif alistar - ano > 18:
    maior = idade - 18
    print(f'Você tem {idade} anos, já passou {maior} anos do tempo de se alistar')