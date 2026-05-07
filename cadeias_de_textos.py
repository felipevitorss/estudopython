frase = 'Curso em Video Python  '
print(frase.count('o'))
print(len(frase))
print(frase.upper())
print(frase.lower())
print(len(frase.strip()))
print(frase.replace('Python' , 'Android'))
frase = frase.replace('Python' , 'Android')
print(frase)
print('Curso' in frase)
print(frase.find('Curso'))
print(frase.split())
palavra = "".join()
lista = ['a','b','c','d']
escolha = str(input('Escolha uma letra')).strip().lower()
if escolha not in lista:
    print('Escolha apenas entre A, B, C ou D')