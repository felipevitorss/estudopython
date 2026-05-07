#nome = str(input('Qual seu nome? ')).strip()
#if nome.upper() == 'FELIPE':
#    print('Que nome lindo o seu nome!')
#else:
#    print('Seu nome é tão comum!')
#print('Bom dia, {}!'.format(nome))

n1 = float(input('Digite a primeira nota: '))
n2 = float(input('Digite a segunda nota: '))
m = (n1+n2)/2
print('A sua média foi {:.1f}!'.format(m))
if m >= 6.0:
    print('A sua média foi boa, PARABÉNS!')
else:
    print('A sua média foi ruim, ESTUDE MAIS!')