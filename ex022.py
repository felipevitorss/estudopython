nome = str(input('Digite o nome completo: ')).strip() #recebe valor em string e anula os espaços no começo e fim
print('O seu nome completo em maiúsculo fica:',nome.upper()) #mostra o nome em maiusculo
print('O seu nome completo em minúsculo fica: ',nome.lower()) #mostra o nome em minusculo
dividido = nome.split() #enumera cada palavra começando do número 0
nome2 = "".join(dividido) #juntar textos em uma única string
print(f'O seu nome tem {len(nome2)} caracteres') #conta e mostra o resultado da quantidade de caracteres
print(f'O seu primeiro nome tem {len(dividido[0])} caracteres') #mostra o resultado da quantidade de caracteres do primeiro nome