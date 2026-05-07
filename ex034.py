salario = float(input('Qual o sálario do funcionário? R$')) #recebe um valor real
if salario <= 1250: #caso o valor digitado seja menor ou igual a 1250
    novo_salario = salario + (salario * 15/100) #calcula um novo salario com 15% de acrescimo
    print('Quem ganhava R${:.2f} passa a ganhar R${:.2f} agora.'.format(salario,novo_salario)) #mostra o resultado 
else: #caso o valor digitado seja maior que 1250
    novo_salario = salario + (salario * 10/100) #calcula um novo salario com 10% de acrescimo
    print('Quem ganhava R${:.2f} passa a ganhar R${:.2f} agora.'.format(salario,novo_salario)) #mostra o resultado