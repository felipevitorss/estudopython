from time import sleep
valor = float(input('Qual o valor do produto? R$'))
print('')
print('Escolha uma opção:')
print('1:Pagamento à vista(dinheiro/cheque)')
print('2:Pagamento à vista (cartão de crédito)')
print('3:Pagamento no cartão de crédito (2x)')
print('4:Pagamento no cartão de crédito (3x ou mais) com 20% de juros')
print('')
opcao = int(input('Escolha a forma de pagamento: ')) #recebe um valor inteiro

print('Espere um momento...')
print('')
sleep(2) #função de esperar
if opcao == 1: #caso valor seja 1 
    valor_desc = valor-(valor*(10/100)) #calcula o desconto de 10%
    print(f'O seu produto teve 10% de desconto seu novo valor passa a ser R${valor_desc}') #mostra o resultado
elif opcao == 2: #caso valor seja 2
    valor_desc = valor-(valor*(5/100)) #calcula o desconto de 5%
    print(f'O seu produto teve 5% de desconto seu novo valor passar a ser R${valor_desc}') #mostra o resultado
elif opcao == 3: #caso valor seja 3
    valor_dividio = valor / 2 #calcula o valor dividivo em 2x
    print(f'O valor do seu produto é R${valor} e ficará 2 parcelas de R${valor_dividio}') #mostra o resultado
elif opcao == 4: #caso valor seja 4
    juros = valor+(valor*(20/100)) #calcula o valor com um juros de 20%
    total_parc = int(input('Quantas parcelas? ')) #recebe um valor inteiro
    parcelas = juros / total_parc #calucla as parcelas com juros
    print(f'O valor do seu produto é R${valor}') #mostra o resultado
    print('O valor do seu produto com 20% de juros fica R${} e ficará {} parcelas de R${:.2f}'.format(juros,total_parc,parcelas)) #mostra o resultado
else: #caso o valor digitado não esteja entre 1 e 4
    print('Opção inválida!!') #mostra o resultado