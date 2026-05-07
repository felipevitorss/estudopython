from time import sleep

print('-='*12)
print('FINANCIAMENTO DO SEU LAR')
print('-='*12)

salario = float(input('Qual o seu sálario? R$'))
casa = float(input('Qual o valor da casa? R$'))
anos = int(input('Em quantos anos será pago? '))

parcelas = casa / (anos*12)
meses = anos * 12

print('ANALISANDO...')
sleep(2)

if parcelas <= salario*(30/100):
    print('Seu financiamento foi APROVADO!!')
    print('Você terá de pagar {} mensalidades de R${:.2f} durante {} anos'.format(meses,parcelas,anos))
elif parcelas > salario*(30/100):
    print('Para pagar uma casa de R${} em {}, sua prestação ficaria R${:.2f}  Seu financiamento foi NEGADO!!'.format(casa,anos,parcelas))