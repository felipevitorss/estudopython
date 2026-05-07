numero = int(input('Digite um número (entre 0 e 9999): ')) #recebe um valor inteiro
u = numero // 1 % 10 #calcula a divisão inteira por 1 e o resto da divisão por 10 e mostra a unidade
d = numero // 10 % 10 #calcula a divisão inteira por 1 e o resto da divisão por 10 e mostra a dezena
c = numero // 100 % 10 #calcula a divisão inteira por 1 e o resto da divisão por 10 e mostra a centena
m = numero // 1000 % 10 #calcula a divisão inteira por 1 e o resto da divisão por 10 e mostra o milhar
print(f'Analisando o número {numero}') #mostra o resultado
print(f'Unidade: {u}') #mostra o resultado
print(f'Dezena: {d}') #mostra o resultado
print(f'Centena: {c}') #mostra o resultado
print(f'Milhar: {m}') #mostra o resultado
