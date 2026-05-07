salario = float(input('Digite o salário: '))

novo_salario = float(salario+(salario*15/100))

print('Com aumento de 15% o seu salário passa a ser R${:.2f}'.format(novo_salario))