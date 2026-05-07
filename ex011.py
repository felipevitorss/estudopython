altura = float(input('Digite a altura da parede: ')) #recebe um valor real
largura = float(input('Digite a largura da parede :')) #recebe um valor real

area = altura*largura #calculo da área
tinta = area/2 #calculo da tinta que será ultilizada

print(f'A parede tem {area} m², serão necessários {tinta} litros de tinta para pinta-la') #mostra na tela o resultado