# Mazeflip
# Alexis CHEVAL, Quentin AMYOT, Constance GANOT, Mathieu ROCANCOURT
from pygame import Surface

from classes.settings import pygame, TAILLE_BLOC, PATH

vec = pygame.math.Vector2


class Platform(pygame.sprite.Sprite):
    """Affichage d'un bloc"""

    def __init__(self, pos, *groups):
        super().__init__(*groups)
        self.image = Surface((TAILLE_BLOC, TAILLE_BLOC))
        self.image = pygame.image.load(PATH + "/pictures/wall.png").convert_alpha()
        self.rect = self.image.get_rect(topleft=pos)


class Fin(pygame.sprite.Sprite):
    """Affichage du bloc de sortie"""

    def __init__(self, pos, *groups):
        super().__init__(*groups)
        self.image = pygame.image.load(PATH + "/pictures/portal.png").convert_alpha()
        self.image.set_colorkey((0, 0, 0))
        self.image = pygame.transform.scale(self.image, (TAILLE_BLOC, TAILLE_BLOC))
        self.rect = self.image.get_rect(topleft=pos)
