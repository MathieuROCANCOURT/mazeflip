# Mazeflip
# Alexis CHEVAL, Quentin AMYOT, Constance GANOT, Mathieu ROCANCOURT

import pygame
import random

from classes.settings import DIMENSIONS_ECRAN, PATH, TAILLE_BLOC
from classes import joueur, camera, ia, grille, sprites

FONT_PATH = PATH + "/fonts/RobotoCondensed-Bold.ttf"


class Mazeflip(object):
    def __init__(self):
        """Initialisation du jeu"""
        pygame.init()
        self.screen = pygame.display.set_mode(DIMENSIONS_ECRAN.size)
        pygame.display.set_caption("Mazeflip")
        pygame.font.init()
        self.font = pygame.font.Font(FONT_PATH, 26)
        self.timer = pygame.time.Clock()
        self.perso = None
        self.ia = None
        self.entities = None
        self.joueur = None
        self.niveau = 1
        self.couleur = 0
        self.vert = 0
        self.current_frame = 0
        self.last_update = 0
        self.spritesheet = pygame.image.load(PATH + "/pictures/spritesheet.png").convert_alpha()
        self.logo = pygame.image.load(PATH + "/pictures/logo.png").convert_alpha()
        self.frames_feu = [self.get_image(42, 0, 21, 24), self.get_image(42, 24, 21, 24),
                           self.get_image(42, 48, 21, 24), self.get_image(42, 72, 21, 24)]
        self.angle = 0

    def construction(self, perso):
        """Construction du niveau"""
        plateformes = pygame.sprite.Group()
        plateforme_fin = pygame.sprite.Group()
        lignes = 20
        colonnes = 20
        labyrinthe = grille.Grille(lignes, colonnes)
        matrice = labyrinthe.matrice()

        self.joueur = joueur.Joueur(plateformes, plateforme_fin, (labyrinthe.vide()[0], labyrinthe.vide()[1]), perso)
        self.ia = ia.IA(plateformes, plateforme_fin, (labyrinthe.vide()[0], labyrinthe.vide()[1]), matrice, lignes,
                        colonnes, labyrinthe.coord_murs(), labyrinthe.coord_entree(), labyrinthe.coord_sortie())
        largeur_niveau = colonnes * TAILLE_BLOC
        hauteur_niveau = lignes * TAILLE_BLOC
        self.entities = camera.Camera(self.joueur, self.ia, pygame.Rect(0, 0, largeur_niveau, hauteur_niveau))

        # Construction du labyrinthe
        x = y = 0
        for row in matrice:
            for col in row:
                if col == 0 or col == 4:
                    sprites.Platform((x, y), plateformes, self.entities)
                if col == 3:
                    sprites.Fin((x, y), plateforme_fin, self.entities)
                x += grille.TAILLE_BLOC
            y += grille.TAILLE_BLOC
            x = 0

    def boucle(self):
        """Boucle principale de jeu"""
        self.angle = 0
        background = pygame.image.load(PATH + "/pictures/back.jpg").convert_alpha()
        while 1:
            for e in pygame.event.get():
                if e.type == pygame.QUIT:
                    return
                if e.type == pygame.KEYDOWN and e.key == pygame.K_ESCAPE:
                    return

                # Si on appuie sur d, on tourne le labyrinthe de 90° horaire
                if e.type == pygame.KEYDOWN and e.key == pygame.K_d:
                    self.angle += 90
                    if self.angle >= 360:
                        self.angle = 0
                    background = pygame.transform.rotate(background, 90)
                    self.joueur.anglej(self.angle)

                # Si on appuie sur q, on tourne le labyrinthe de 90° antihoraire
                if e.type == pygame.KEYDOWN and e.key == pygame.K_q:
                    if self.angle == 0:
                        self.angle = 360
                    self.angle -= 90
                    background = pygame.transform.rotate(background, -90)
                    self.joueur.anglej(self.angle)

            if self.joueur.finj():
                self.ecran_fin()
                return

            if self.ia.fin_ia():
                self.ecran_game_over()
                return

            self.entities.update()
            self.screen.blit(background, (0, 0))
            self.entities.draw(self.screen)
            if self.angle != 0:
                self.screen.blit(pygame.transform.rotate(self.screen, -self.angle), (0, 0))
            pygame.display.update()
            self.timer.tick(60)

    def ecran_start(self):
        """Boucle de l'écran start"""
        for frame in range(len(self.frames_feu)):
            self.frames_feu[frame] = pygame.transform.scale(self.frames_feu[frame], (700, 700))
        self.screen.fill((0, 0, 0))

        while 1:
            for e in pygame.event.get():
                if e.type == pygame.QUIT:
                    return
                if e.type == pygame.KEYDOWN and e.key == pygame.K_ESCAPE:
                    return

            now = pygame.time.get_ticks()
            if now - self.last_update > 150:
                self.last_update = now
                self.current_frame = (self.current_frame + 1) % len(self.frames_feu)
                feu = self.frames_feu[self.current_frame]
                self.screen.blit(feu, (50, 50))

            self.screen.blit(self.logo, (800 / 12, 640 / 8))

            self.font = pygame.font.Font(FONT_PATH, 26)
            self.texte("Utilisez les touches directionnelles pour vous déplacer.", 22, (255, 255, 255), 800 / 2,
                       640 / 2)
            self.texte("Q pour tourner le labyrinthe à gauche et D pour tourner le labyrinthe à droite", 22,
                       (255, 255, 255), 800 / 2, 640 * 11 / 20)
            self.texte("Cliquez sur votre personnage :", 22, (255, 255, 255), 800 / 2, 640 * 3 / 5)

            perso1 = pygame.Surface((21, 21))
            perso2 = pygame.Surface((21, 21))
            perso1.blit(self.spritesheet, (0, 0), (0, 84, 21, 21))
            perso2.blit(self.spritesheet, (0, 0), (21, 84, 21, 21))
            perso1 = pygame.transform.scale(perso1, (21 * 8, 21 * 8))
            perso2 = pygame.transform.scale(perso2, (21 * 8, 21 * 8))
            perso1.set_colorkey((0, 0, 0))
            perso2.set_colorkey((0, 0, 0))
            self.screen.blit(perso1, (800 / 4, 640 * 3 / 4))
            self.screen.blit(perso2, (800 / 4 + 21 * 8 * 1.5, 640 * 3 / 4))
            perso1_rect = pygame.Rect(800 / 4, 640 * 3 / 4, 21 * 8, 21 * 8)
            perso2_rect = pygame.Rect(800 / 4 + 21 * 8 * 1.5, 640 * 3 / 4, 21 * 8, 21 * 8)

            if pygame.mouse.get_focused():
                x, y = pygame.mouse.get_pos()
                collide1 = perso1_rect.collidepoint(x, y)
                collide2 = perso2_rect.collidepoint(x, y)

                if collide1:
                    pressed = pygame.mouse.get_pressed()
                    if pressed[0]:
                        self.timer = pygame.time.Clock()
                        self.perso = 0
                        self.construction(self.perso)
                        self.boucle()
                        return

                if collide2:
                    pressed = pygame.mouse.get_pressed()
                    if pressed[0]:
                        self.timer = pygame.time.Clock()
                        self.perso = 1
                        self.construction(self.perso)
                        self.boucle()
                        return

            pygame.display.flip()

    def ecran_fin(self):
        """Boucle de l'écran de fin"""
        while 1:
            for e in pygame.event.get():
                if e.type == pygame.QUIT:
                    return
                if e.type == pygame.KEYDOWN and e.key == pygame.K_ESCAPE:
                    return
                if e.type == pygame.KEYDOWN and e.key == pygame.K_SPACE:
                    self.timer = pygame.time.Clock()
                    self.niveau += 1
                    self.construction(self.perso)
                    self.boucle()
                    return
            self.font = pygame.font.Font(FONT_PATH, 26)
            if self.niveau != 100:
                self.texte("Le niveau %d est réussi, appuyez sur espace pour continuer" % self.niveau, 22,
                           (255, 255, 255), 800 / 2, 640 * 3 / 5)
                pygame.display.flip()
            else:
                self.texte("Tous les niveaux sont terminés, appuyez sur échap pour fermer le jeu", 22,
                           (255, self.vert, 0), 800 / 2, 640 * 3 / 5)
                pygame.display.flip()
                pygame.time.delay(13)
                self.couleur += 1
                if self.couleur >= 120:
                    self.vert = self.vert - 1
                else:
                    self.vert += 1
                if self.couleur == 238:
                    self.couleur = 0
                for e in pygame.event.get():
                    if e.type == pygame.QUIT:
                        return
                    if e.type == pygame.KEYDOWN and e.key == pygame.K_ESCAPE:
                        return

    def ecran_game_over(self):
        """Boucle de l'écran de fin"""
        while 1:
            for e in pygame.event.get():
                if e.type == pygame.QUIT:
                    return
                if e.type == pygame.KEYDOWN and e.key == pygame.K_ESCAPE:
                    return
                if e.type == pygame.KEYDOWN and e.key == pygame.K_SPACE:
                    self.niveau = 1
                    random.seed(0)
                    self.ecran_start()
                    return
            self.font = pygame.font.Font(FONT_PATH, 40)
            self.texte("GAME OVER", 40, (255, 0, 0), 800 / 2, 640 * 3 / 5)
            self.texte("Appuyez sur espace pour recommencer", 22, (255, 0, 0), 800 / 2, 640 * 4 / 5)
            pygame.display.flip()

    def texte(self, text, size, color, x, y):
        """Fonction d'affichage du texte"""
        shadow_offset = 1 + (size // 15)
        shadow_color = (0, 0, 0)
        text_surface = self.font.render(text, True, shadow_color)
        text_rect = text_surface.get_rect()
        text_rect.midtop = (x, y)

        self.screen.blit(text_surface, (text_rect.x + shadow_offset, text_rect.y + shadow_offset))
        text_surface = self.font.render(text, True, color)
        self.screen.blit(text_surface, text_rect)

    def get_image(self, x, y, width, height):
        """Extrait l'image d'une spritesheet"""
        image = pygame.Surface((width, height))
        image.blit(self.spritesheet, (0, 0), (x, y, width, height))
        image = pygame.transform.scale(image, (width * 3, height * 3))
        return image
