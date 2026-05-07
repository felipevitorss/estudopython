from time import sleep #importa a biblioteca time

print('-='*12)
print('FINANCIAMENTO DO SEU LAR')
print('-='*12)

salario = float(input('Qual o seu sálario? R$')) #recebe um valor real
casa = float(input('Qual o valor da casa? R$')) #recebe um valor real 
anos = int(input('Em quantos anos será pago? ')) #recebe um valor inteiro

parcelas = casa / (anos*12) #calcula o valor das parcelas
meses = anos * 12 #calcula a quantidade de meses a depender dos anos

print('ANALISANDO...')
sleep(2) #função que faz esperar

if parcelas <= salario*(30/100): #confirma se as parcelas irão ficar menor ou igual a 30% do salario total
    print('Seu financiamento foi APROVADO!!') #mostra o resultado
    print('Você terá de pagar {} mensalidades de R${:.2f} durante {} anos'.format(meses,parcelas,anos)) #mostra o resultado
elif parcelas > salario*(30/100): #confirma se as parcelas irão ficar maior que 30% do salario total
    print('Para pagar uma casa de R${} em {}, sua prestação ficaria R${:.2f}  Seu financiamento foi NEGADO!!'.format(casa,anos,parcelas)) #mostra o resultado