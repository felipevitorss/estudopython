nota1 = float(input('Digite a primeira nota: ')) #recebe um valor real
nota2 = float(input('Digite a segunda nota: ')) #recebe um valor real

media = (nota1 + nota2)/2 #faz o calculo da média

if media < 5.0: #caso a media seja menor que 5
    print(f'A sua média foi de {media}, abaixo do minimo para recuperação. REPROVADO!!') #mostra o resultado
elif media >= 5.0 and media < 7: #caso a média fique entre 5 e 6.9
    print(f'A sua média foi de {media}, você está de RECUPERAÇÃO!!') #mostra o resultado
else: 
    media >= 7.0 #caso a média seja igual ou superior a 7
    print(f'A sua média foi de {media}, parabéns você foi APROVADO!!') #mostra o resultado