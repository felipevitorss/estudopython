viagem = float(input('Qual a distância da sua viagem? '))
print(f'Você está prestes a começar uma viagem de {viagem}km')
if viagem > 200:
    preco = viagem * 0.45
    print('E o preço da sua passagem será de R${:.2f}'.format(preco))
else:
    preco = viagem * 0.50
    print('E o preço da sua passagem será de R${:.2f}'.format(preco))