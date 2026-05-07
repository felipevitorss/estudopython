cidade = str(input('Digite o nome de uma cidade: ')).strip() #recebe uma string e corta os espaços antes e depois da palavra digitada
print(cidade[:5].upper() == 'SANTO') #mostra o resultado caso o nome da cidade comece com 'santo'
