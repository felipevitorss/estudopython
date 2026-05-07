import pygame #importa a biblioteca pygame
import time #importa a biblioteca time

pygame.mixer.init() #inicia o sistema de audio
pygame.mixer.music.load('ChallengetheWind-RhapsodyofFire.mp3') #nome da música no arquivo
pygame.mixer.music.set_volume(0.8) #regula o volume 
pygame.mixer.music.play() #inicia a música

time.sleep(10)   # toca por 10 segundos (aumente o número)
pygame.mixer.music.stop() #pausar a música