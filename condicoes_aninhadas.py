nome = str(input('Qual é seu nome? ')).strip()
if nome.upper() == 'FELIPE':
    print('Que nome bonito!')
elif nome.upper() == 'PEDRO' or nome.upper() == 'MARIA' or nome.upper() == 'PAULO':
    print('Seu nome é bme popular no Brasil.')
else:
    print('Seu nome é bem normal.')
print(f'Tenha um bom dia, {nome}')