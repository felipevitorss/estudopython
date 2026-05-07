import pygame
import time

pygame.mixer.init()
pygame.mixer.music.load('ChallengetheWind-RhapsodyofFire.mp3')
pygame.mixer.music.set_volume(0.8)
pygame.mixer.music.play()

time.sleep(10)   # toca por 10 segundos (aumente o número)
pygame.mixer.music.stop()