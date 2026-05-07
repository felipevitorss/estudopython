salario = float(input('Digite o salário: ')) #recebe um valor real

novo_salario = float(salario+(salario*15/100)) #realiza o caulculo do aumento salarial

print('Com aumento de 15% o seu salário passa a ser R${:.2f}'.format(novo_salario)) #mostra na tela o resultado