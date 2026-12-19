# Mazeflip
# Alexis CHEVAL, Quentin AMYOT, Constance GANOT, Mathieu ROCANCOURT

import os
import pygame
from pygame import *
from settings import *
vec = pygame.math.Vector2

class Platform(pygame.sprite.Sprite):
    """Affichage d'un bloc"""
    def __init__(self, pos, *groups):
        super().__init__(*groups)
        self.image = Surface((TAILLE_BLOC, TAILLE_BLOC))
        self.image = pygame.image.load(PATH + "/data/wall.png").convert_alpha()
        self.rect = self.image.get_rect(topleft=pos)

class Fin(pygame.sprite.Sprite):
    """Affichage du bloc de sortie"""
    def __init__(self, pos, *groups):
        super().__init__(*groups)
        self.image = pygame.image.load(PATH + "/data/portal.png").convert_alpha()
        self.image.set_colorkey((0,0,0))
        self.image = pygame.transform.scale(self.image, (TAILLE_BLOC, TAILLE_BLOC))
        self.rect = self.image.get_rect(topleft=pos)

'''
class Fin(pygame.sprite.Sprite):
    """Affichage du bloc de sortie"""
    def __init__(self, pos, *groups):
        super().__init__(*groups)
        self.spritesheet = pygame.image.load(PATH + "/data/spritesheet.png").convert_alpha()
        self.frames_portail = [self.get_image(65, 0, 32, 32),self.get_image(65, 32, 32, 32),self.get_image(65, 64, 32, 32),self.get_image(65, 96, 32, 32),self.get_image(65, 128, 32, 32)]
        for frame in range(len(self.frames_portail)):
            self.frames_portail[frame].set_colorkey((0,0,0))
            self.frames_portail[frame] = pygame.transform.scale(self.frames_portail[frame], (TAILLE_BLOC, TAILLE_BLOC))
        self.image = self.frames_portail[0]
        self.rect = self.image.get_rect(topleft=pos)

    def get_image(self, x, y, width, height):
        """Extrait l'image d'une spritesheet"""
        image = pygame.Surface((width, height))
        image.blit(self.spritesheet, (0, 0), (x, y, width, height))
        image = pygame.transform.scale(image, (width * 3, height * 3))
        return image
'''
