n1 = float(input('Digite um número: ')) #recebe um valor real
n2 = float(input('Digite outro número: ')) #recebe um valor real

if n1 > n2: #caso o primeiro valor seja maior que o segundo
    print(f'O primeiro valor foi {n1} é maior que o segundo valor {n2}') #mostra o resultado
elif n2 > n1: #caso o segundo valor seja maior que o primeiro
    print(f'O segundo valor {n2} é maior que o primeiro valor {n1}') #mostra o resultado
else: 
    n1 == n2 #caso ambos os valores sejam iguais
    print('Não existe valor maior, ambos são iguais ') #mostra o resultado