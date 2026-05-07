from time import sleep
valor = float(input('Qual o valor do produto? R$'))
print('')
print('Escolha uma opção:')
print('1:Pagamento à vista(dinheiro/cheque)')
print('2:Pagamento à vista (cartão de crédito)')
print('3:Pagamento no cartão de crédito (2x)')
print('4:Pagamento no cartão de crédito (3x ou mais) com 20% de juros')
print('')
opcao = int(input('Escolha a forma de pagamento: '))

print('Espere um momento...')
print('')
sleep(2)
if opcao == 1:
    valor_desc = valor-(valor*(10/100))
    print(f'O seu produto teve 10% de desconto seu novo valor passa a ser R${valor_desc}')
elif opcao == 2:
    valor_desc = valor-(valor*(5/100))
    print(f'O seu produto teve 5% de desconto seu novo valor passar a ser R${valor_desc}')
elif opcao == 3:
    valor_dividio = valor / 2
    print(f'O valor do seu produto é R${valor} e ficará 2 parcelas de R${valor_dividio}')
elif opcao == 4:
    juros = valor+(valor*(20/100))
    total_parc = int(input('Quantas parcelas? '))
    parcelas = juros / total_parc
    print(f'O valor do seu produto é R${valor}')
    print('O valor do seu produto com 20% de juros fica R${} e ficará {} parcelas de R${:.2f}'.format(juros,total_parc,parcelas))
else:
    print('Opção inválida!!')