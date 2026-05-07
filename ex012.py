preco = float(input('Digite o preço do produto: R$')) #recebe um valor real

desc = float(preco-(preco*5/100)) #realiza o calculo do desconto
print('O valor do produto com 5% de desconto fica R${:.2f}'.format(desc)) #mostra na tela