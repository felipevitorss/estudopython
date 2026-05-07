n1 = int(input('Digite o primeiro valor: ')) #recebe um valor inteiro
n2 = int(input('Digite o segundo valor: ')) #recebe um valor inteiro
n3 = int(input('Digite o terceiro valor: ')) #recebe um valor inteiro
if n1 > n2 and n1 > n3: #primeiro valor maior que o segundo, e o primeiro maior que o terceiro
    print(f'O maior valor digitado foi {n1}') #mostra o resultado
if n2 > n1 and n2 > n3: #segundo valor maior que o primeiro, e o segundo maior que o terceiro
    print(f'O maior valor digitado foi {n2}') #mostra o resultado
if n3 > n1 and n3 > n2: #terceiro valor maior que o primeiro, e o terceiro maior que o segundo
    print(f'O maior valor digitado foi {n3}') #mostra o resultado
if n1 < n2 and n1 < n3: #primeiro valor menor que o segundo, e o primeiro menor que o terceiro
    print(f'O menor valor digitado foi {n1}') #mostra o resultado
if n2 < n1 and n2 < n3: #segundo valor maior que o primeiro, e o segundo menor que o terceiro
    print(f'O menor valor digitado foi {n2}') #mostra o resultado
if n3 < n1 and n3 < n2: #terceiro valor menor que o primeiro, e o segundo maior que o terceiro
    print(f'O menor valor digitado foi {n3}') #mostra o resultado