numero = int(input('Digite um número inteiro qualquer: ')) #recebe um valor inteiro
print('''Escolha uma das bases para conversão:
[ 1 ] Converter para BINÁRIO
[ 2 ] Converter para OCTAL
[ 3 ] Converter para HEXADECIMAL''') #menu de opções

opcao = int(input('Sua opção: ')) #recebe um valor inteiro

if opcao == 1: #caso o valor digitado seja igual a 1 
    print(f'{numero} Convertido para BINÁRIO é igual a {bin(numero)[2:]}') #mostra o resultado em binário
elif opcao == 2: #caso o valor digitado seja igual a 2 
    print(f'{numero} Convertido para OCTAL é igual a {oct(numero)[2:]}') #mostra o resultado em octal
elif opcao == 3: #caso o valor digitado seja igual a 3
    print(f'{numero} Convertido para HEXADECIMAL é igual a {hex(numero)[2:]}') #mostra o resultado em hexadecimal
else: #caso o valor digitado seja diferente de 1,2 ou 3
    print('Opção inválida! Tente novamente!') #mostra o resultado