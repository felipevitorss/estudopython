nome = str(input('Digite seu nome completo: ')).strip() #recebe uma string e corta os espaços antes e depois da palavra digitada
nome = nome.split() #transforma as palavras digitada em uma lista 
print(f'O seu prmeiro nome é {nome[0]}') #mostra o resultado do primeiro nome da lista
print(f'O seu último nome é {nome[len(nome)-1]}') #mostra o resultado do último nome da lista