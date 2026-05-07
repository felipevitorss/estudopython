preco = float(input('Digite o preço do produto: R$'))

desc = float(preco-(preco*5/100))
print('O valor do produto com 5% de desconto fica R${:.2f}'.format(desc))