salario = float(input('Qual o sálario do funcionário? R$'))
if salario <= 1250:
    novo_salario = salario + (salario * 15/100)
    print('Quem ganhava R${:.2f} passa a ganhar R${:.2f} agora.'.format(salario,novo_salario))
else:
    novo_salario = salario + (salario * 10/100)
    print('Quem ganhava R${:.2f} passa a ganhar R${:.2f} agora.'.format(salario,novo_salario))