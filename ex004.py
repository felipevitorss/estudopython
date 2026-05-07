n = input('Digite algo: ') #recebe um valor qualquer (letra ou número)
print('O tipo primitivo do valor digitado é:',type(n)) #mostra o tipo 
print('Alfa número?', n.isalnum()) #confirma se alfanúmerico
print('Número decimal?', n.isdecimal()) #confirma se é decimal
print('É um digito?', n.isdigit()) #confirma se é um digito
print('É um número?', n.isnumeric()) #confirma se é um número
print('Está em maiúscula?', n.isupper()) #confirma se está um maiuscula
print('Está em minúsculo?', n.islower()) #confirma se está um minuscula