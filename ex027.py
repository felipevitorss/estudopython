nome = str(input('Digite seu nome completo: ')).strip()
nome = nome.split()
print(f'O seu prmeiro nome é {nome[0]}')
print(f'O seu último nome é {nome[len(nome)-1]}')