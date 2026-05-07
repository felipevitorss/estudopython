from datetime import date #importa a biblioteca datetime
ano = int(input('Qual ano você nasceu? ')) #recebe um valor inteiro

alistar = date.today().year #recebe o ano atual
idade = alistar - ano #calcula a idade de acordo com o ano atual 

if alistar - ano < 18: #caso idade seja menor de 18
    menor = 18 - idade #calcula quantos anos ainda faltam para completar 18 anos
    print(f'Você tem {idade} anos, ainda não pode se alistar, ainda faltam {menor} anos') #mostra o resultado
elif alistar - ano == 18: #caso sua idade seja igual a 18 anos
    print(f'Você já pode se alistar, pois você tem {idade} anos') #mostra o resultado
elif alistar - ano > 18: #caso idade seja maior que 18 anos 
    maior = idade - 18 #calcula quanto tempo de quando se tinha 18 anos
    print(f'Você tem {idade} anos, já passou {maior} anos do tempo de se alistar') #mostra o resultado