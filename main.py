import pygame
import random
pygame.init()

screen_width,screen_height = 500,400
movement_speed = 5
font_size = 72
background_image = pygame.transform.scale(pygame.image.load("bg.jpg"),(screen_width,screen_height))
font = pygame.font.SysFont("Times New Roman",font_size)

class Sprite (pygame.sprite.Sprite):
    def __init__(self,colour,heght,width):
        super().__init__()