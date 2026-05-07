import random

# Lista com os 27 jogadores (edite com os nomes reais)
jogadores = [
    "Jogador1", "Jogador2", "Jogador3", "Jogador4", "Jogador5",
    "Jogador6", "Jogador7", "Jogador8", "Jogador9", "Jogador10",
    "Jogador11", "Jogador12", "Jogador13", "Jogador14", "Jogador15",
    "Jogador16", "Jogador17", "Jogador18", "Jogador19", "Jogador20",
    "Jogador21", "Jogador22", "Jogador23", "Jogador24", "Jogador25",
    "Jogador26", "Jogador27"
]

# Verificação básica
if len(jogadores) != 27:
    print("A lista precisa ter exatamente 27 jogadores.")
    exit()

# Embaralhar os jogadores
random.shuffle(jogadores)

# Dividir em 3 times
time1 = jogadores[:9]
time2 = jogadores[9:18]
time3 = jogadores[18:]

# Exibir os times
print("Time 1:")
for j in time1:
    print("-", j)

print("\nTime 2:")
for j in time2:
    print("-", j)

print("\nTime 3:")
for j in time3:
    print("-", j)