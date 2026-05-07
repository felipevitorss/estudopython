nota1 = float(input('Digite a primeira nota: '))
nota2 = float(input('Digite a segunda nota: '))

media = (nota1 + nota2)/2

if media < 5.0:
    print(f'A sua média foi de {media}, abaixo do minimo para recuperação. REPROVADO!!')
elif media >= 5.0 and media < 7:
    print(f'A sua média foi de {media}, você está de RECUPERAÇÃO!!')
else: 
    media >= 7.0
    print(f'A sua média foi de {media}, parabéns você foi APROVADO!!')