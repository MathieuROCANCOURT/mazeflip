# Mazeflip
# Alexis CHEVAL, Quentin AMYOT, Constance GANOT, Mathieu ROCANCOURT

import pygame

from classes.solveur import AStar
from classes.settings import PATH, TAILLE_BLOC

vec = pygame.math.Vector2


class IA(pygame.sprite.Sprite):
    """Sprite et comportement de l'IA"""

    def __init__(self, platforms, platforms_fin, pos, matrice, lignes, colonnes, coord_murs, coord_entree, coord_sortie,
                 *groups):
        super().__init__(*groups)

        # Attributs de résolution A*
        self.lignes = lignes
        self.colonnes = colonnes
        self.coord_murs = coord_murs
        self.coord_entree = coord_entree
        self.coord_sortie = coord_sortie
        self.path_switch = False
        self.top_depart = False
        self.changement_case = False
        self.path_pos = 0
        self.pixels_depart = None
        self.tuple_depart = None
        self.gap_saut = 0
        self.update_ia = pygame.time.get_ticks()
        self.stuck = False

        # Attributs généraux
        self.vel = pygame.Vector2((0, 0))  # Vecteur positionnel
        self.fin = False  # Si True, le jeu est fini
        self.angle = 0  # Angle de départ
        self.pos = pos  # Position de départ de l'IA (pixel)
        self.marche = False  # Si l'IA marche
        self.saute = False  # Si l'IA saute
        self.auSol = False  # Si l'IA est au sol
        self.direction = False  # Direction de l'IA (False = droite, True = Gauche)
        self.vitesse = 0  # Vitesse de l'IA au départ
        self.force_saut = 11  # Force du saut

        # Attributs graphiques
        self.platforms = platforms  # Groupe de sprites des plateformes
        self.platforms_fin = platforms_fin  # Groupe de sprites des plateformes
        self.spritesheet = pygame.image.load(
            PATH + "/pictures/spritesheet.png").convert_alpha()  # Importation de la spritesheet
        self.load_images()  # Charge les images des spritesheets dans des tableaux
        self.current_frame = 0  # Frame en cours
        self.last_update = 0  # Decompte des ticks
        self.image = self.frames_repos_r[0]  # Sprite de l'IA
        self.rect = self.image.get_rect(center=self.pos)  # Rectangle contenant le sprite de l'IA
        self.pos_tuple = self.coord_tuple()  # Position de départ de l'IA (tuple)

    def fil_ariane(self, pos_tuple):
        """Calcul des vecteurs directionnels par A*"""
        self.solveur = AStar()
        self.solveur.init_grid(self.lignes, self.colonnes, self.coord_murs, pos_tuple, self.coord_sortie)
        self.pathsolved = self.solveur.solve()
        self.path = []
        for i in self.pathsolved: self.path.append(list(i))
        self.directvects = self.tupletovects(self.path)
        self.path_pos = 0

    def angle_j(self, angle):
        """Mutateur d'angle"""
        self.angle = angle

    def fin_ia(self):
        """Getter de fin de jeu"""
        return self.fin

    def get_image(self, x, y, width, height):
        """Extrait l'image d'une spritesheet"""
        image = pygame.Surface((width, height))
        image.blit(self.spritesheet, (0, 0), (x, y, width, height))
        image = pygame.transform.scale(image, (width * 3, height * 3))
        return image

    def load_images(self):
        """Charge les images des spritesheets dans des tableaux"""

        # Frames de marche
        self.frames_marche_r = [self.get_image(65, 0, 23, 23), self.get_image(65, 23, 23, 23)]
        self.frames_marche_l = []
        for frame in self.frames_marche_r:
            frame.set_colorkey((0, 255, 0))
            self.frames_marche_l.append(pygame.transform.flip(frame, True, False))

        # Frames de saut
        self.frames_saut_r = [self.get_image(65, 2 * 23, 23, 23), self.get_image(65, 3 * 23, 23, 23)]
        self.frames_saut_l = []
        for frame in self.frames_saut_r:
            frame.set_colorkey((0, 255, 0))
            self.frames_saut_l.append(pygame.transform.flip(frame, True, False))

        # Frames de repos
        self.frames_repos_r = [self.get_image(65, 4 * 23, 23, 23), self.get_image(65, 5 * 23, 23, 23)]
        self.frames_repos_l = []
        for frame in self.frames_repos_r:
            frame.set_colorkey((0, 255, 0))
            self.frames_repos_l.append(pygame.transform.flip(frame, True, False))

    def update(self):
        """Mise à jour de l'état du sprite de l'IA"""

        self.collide_fin(self.platforms_fin)  # On détecte la collision avec le bloc de fin
        self.animation()  # On anime l'IA

        # Au début, on génère un fil d'ariane
        if self.top_depart == False:
            self.top_depart = True
            self.pixels_depart = self.coord_pixels()
            self.tuple_depart = self.coord_tuple()
            self.fil_ariane(self.coord_tuple())

        # Si l'IA tombe
        if self.directvects[self.path_pos][0] > 0:
            if self.coord_tuple() != self.tuple_depart:
                if self.path_pos < len(self.directvects) - 1: self.path_pos += 1
                self.update_ia = pygame.time.get_ticks()
                self.pixels_depart = self.coord_pixels()

        # Si l'IA se déplace selon l'axe gauche-droite
        if abs(self.coord_pixels()[0] - self.pixels_depart[0]) >= TAILLE_BLOC:
            if list(self.coord_tuple()) not in self.path:
                self.stuck = True
            else:
                if self.path_pos < len(self.directvects) - 1: self.path_pos += 1
                self.update_ia = pygame.time.get_ticks()
                self.pixels_depart = self.coord_pixels()

        # Si l'IA saute
        if self.directvects[self.path_pos][0] < 0:
            if abs(self.coord_pixels()[1] - self.pixels_depart[1]) >= TAILLE_BLOC / 2:
                if self.path_pos < len(self.directvects) - 1: self.path_pos += 1
                self.update_ia = pygame.time.get_ticks()
                self.pixels_depart = self.coord_pixels()

        # Si l'IA est bloquée
        if self.stuck:
            self.stuck = False
            self.pixels_depart = self.coord_pixels()
            self.tuple_depart = self.coord_tuple()
            self.fil_ariane(self.coord_tuple())

        if pygame.time.get_ticks() - self.update_ia >= 3000:
            self.fil_ariane(self.coord_tuple())

        deplacement = self.directvects[self.path_pos]

        # Evénements de déplacement
        #pressed = pygame.key.get_pressed()
        haut = deplacement[0] < 0
        gauche = deplacement[1] < 0
        droite = deplacement[1] > 0

        if haut:
            # Saut seulement si au sol
            #if deplacement[0] < -1: self.force_saut = 15
            if deplacement[0] < -1 and deplacement[0] >= -2: self.force_saut = 14
            if deplacement[0] < -2 and deplacement[0] >= -4: self.force_saut = 17
            if self.angle == 0 and self.auSol:
                self.vel.y = -self.force_saut
            elif self.angle == 180 and self.auSol:
                self.vel.y = self.force_saut
            elif self.angle == 90 and self.auSol:
                self.vel.x = -self.force_saut
            elif self.angle == 270 and self.auSol:
                self.vel.x = self.force_saut
            if not self.saute: self.saute = True

        if gauche:
            # On déplace le joueur vers la gauche
            if self.angle == 0:
                self.vel.x = -self.vitesse
            elif self.angle == 180:
                self.vel.x = self.vitesse
            elif self.angle == 90:
                self.vel.y = self.vitesse
            elif self.angle == 270:
                self.vel.y = -self.vitesse
            if not self.direction: self.direction = True

        if droite:
            # On déplace le joueur vers la droite
            if self.angle == 0:
                self.vel.x = self.vitesse
            elif self.angle == 180:
                self.vel.x = -self.vitesse
            elif self.angle == 90:
                self.vel.y = -self.vitesse
            elif self.angle == 270:
                self.vel.y = self.vitesse
            if self.direction: self.direction = False

        if not self.auSol:
            self.vitesse = 2
            # Accélération avec gravité seulement dans l'air
            if self.angle == 0:
                self.vel += pygame.Vector2((0, 0.3))
            elif self.angle == 180:
                self.vel += pygame.Vector2((0, -0.3))
            elif self.angle == 90:
                self.vel += pygame.Vector2((0.3, 0))
            elif self.angle == 270:
                self.vel += pygame.Vector2((-0.3, 0))
            # vitesse maximale de chute
            if self.vel.y > 50: self.vel.y = 50
            self.saute == True

        if self.auSol:
            self.vitesse = 5

        if self.angle == 0 or self.angle == 180:
            # Si le joueur est statique, il ne bouge pas dans l'axe x
            if not (gauche or droite): self.vel.x = 0
            # Incrementation dans l'axe x
            if self.angle == 0:
                self.rect.left += self.vel.x
            elif self.angle == 180:
                self.rect.right += self.vel.x
            # Collisions dans l'axe x
            self.collide(self.vel.x, 0, self.platforms)
            # Incrementation dans la direction y
            if self.angle == 0:
                self.rect.top += self.vel.y
            elif self.angle == 180:
                self.rect.bottom += self.vel.y
            # si on est en l'air
            self.auSol = False;
            # alors collisions dans l'axe y
            self.collide(0, self.vel.y, self.platforms)

        elif self.angle == 90:
            # Si le joueur est statique, il ne bouge pas dans l'axe y
            if not (gauche or droite): self.vel.y = 0
            # incrementation dans l'axe y
            self.rect.top += self.vel.y
            # alors collisions dans l'axe y
            self.collide(0, self.vel.y, self.platforms)
            # incrementation dans l'axe x
            self.rect.left += self.vel.x
            # si on est en l'air
            self.auSol = False;
            # collisions dans l'axe x
            self.collide(self.vel.x, 0, self.platforms)

        elif self.angle == 270:
            # Si le joueur est statique, il ne bouge pas dans l'axe y
            if not (gauche or droite): self.vel.y = 0
            self.rect.bottom += self.vel.y
            # alors collisions dans l'axe y
            self.collide(0, self.vel.y, self.platforms)
            self.rect.right += self.vel.x
            # si on est en l'air
            self.auSol = False;
            # collisions dans l'axe x
            self.collide(self.vel.x, 0, self.platforms)

    def collide(self, xvel, yvel, platforms):
        if self.angle == 0:
            for p in platforms:
                if pygame.sprite.collide_rect(self, p):
                    if xvel > 0: self.rect.right = p.rect.left
                    if xvel < 0: self.rect.left = p.rect.right
                    if yvel > 0:
                        self.rect.bottom = p.rect.top
                        self.auSol = True
                        self.yvel = 0
                    if yvel < 0: self.rect.top = p.rect.bottom
        if self.angle == 180:
            for p in platforms:
                if pygame.sprite.collide_rect(self, p):
                    if xvel > 0: self.rect.right = p.rect.left
                    if xvel < 0: self.rect.left = p.rect.right
                    if yvel < 0:
                        self.rect.top = p.rect.bottom
                        self.auSol = True
                        self.yvel = 0
                    if yvel > 0: self.rect.bottom = p.rect.top
        elif self.angle == 90:
            for p in platforms:
                if pygame.sprite.collide_rect(self, p):
                    if xvel > 0:
                        self.rect.right = p.rect.left
                        self.auSol = True
                        self.xvel = 0
                    if xvel < 0: self.rect.left = p.rect.right
                    if yvel > 0: self.rect.bottom = p.rect.top
                    if yvel < 0: self.rect.top = p.rect.bottom
        elif self.angle == 270:
            for p in platforms:
                if pygame.sprite.collide_rect(self, p):
                    if xvel < 0:
                        self.rect.left = p.rect.right
                        self.auSol = True
                        self.xvel = 0
                    if xvel > 0: self.rect.right = p.rect.left
                    if yvel > 0: self.rect.bottom = p.rect.top
                    if yvel < 0: self.rect.top = p.rect.bottom

    def collide_fin(self, platforms_fin):
        for p in platforms_fin:
            if pygame.sprite.collide_rect(self, p):
                self.fin = True

    def sauts(self, path):
        """Définit une force de saut pour les vecteurs directionnels"""
        vects = path
        for i in range(50):
            for i in range(0, len(vects) - 1):
                if vects[i][0] == vects[i + 1][0]:
                    vects[i][0] = vects[i][0] + vects[i + 1][0]
                    j = i
        return vects

    def rotation(self):
        """Rotation des sprites du joueur selon l'angle"""
        if self.angle == 90:
            self.image = pygame.transform.rotate(self.image, 90)
        elif self.angle == 180:
            self.image = pygame.transform.rotate(self.image, 180)
        elif self.angle == 270:
            self.image = pygame.transform.rotate(self.image, 270)

    def coord_tuple(self):
        """Tuple de la case où se trouve l'IA en temps réel"""
        coord_pixels_x = (self.rect.center[1])
        coord_pixels_y = (self.rect.center[0])
        coord_tuple = (int((coord_pixels_x // TAILLE_BLOC)), int((coord_pixels_y // TAILLE_BLOC)))
        return coord_tuple

    def coord_pixels(self):
        """Coordonnées en pixels où se trouve l'IA en temps réel"""
        coord_pixels = (int(self.rect.center[0]), int(self.rect.center[1]))
        return coord_pixels

    def tupletopixels(self, coord_tuple):
        """Conversion d'un tuple positionnel en pixels"""
        coord_tuple_x = coord_tuple[0]
        coord_tuple_y = coord_tuple[1]
        coord_pixels = (int((coord_tuple_x * TAILLE_BLOC + TAILLE_BLOC / 2)),
                        int((coord_tuple_y * TAILLE_BLOC + TAILLE_BLOC / 2)))
        return coord_pixels

    def tupletovects(self, tuples):
        """Conversion d'une liste de tuples en liste de vecteurs directionnels"""
        vects = []
        for i in range(len(tuples) - 1):
            vects.append([tuples[i + 1][0] - tuples[i][0], tuples[i + 1][1] - tuples[i][1]])
        return self.sauts(vects)

    def tupletocenter(self, coord_tuple):
        """Retourne le centre des x en pixels d'une case du labyrinthe"""
        coord_tuple_x = coord_tuple[1]
        return ((coord_tuple_x * TAILLE_BLOC) - (TAILLE_BLOC / 2))

    def animation(self):
        """Animation de l'IA"""
        now = pygame.time.get_ticks()

        if self.angle == 0 or self.angle == 180:
            if self.vel.x != 0:
                self.marche = True
            else:
                self.marche = False
        elif self.angle == 90 or self.angle == 270:
            if self.vel.y != 0:
                self.marche = True
            else:
                self.marche = False

        if self.marche:
            if now - self.last_update > 180:
                self.last_update = now
                self.current_frame = (self.current_frame + 1) % len(self.frames_marche_l)
                if self.angle == 0:
                    if self.direction == True:
                        self.image = self.frames_marche_l[self.current_frame]
                        self.rotation()
                    else:
                        self.image = self.frames_marche_r[self.current_frame]
                        self.rotation()
                if self.angle == 90:
                    if self.vel.y < 0:
                        self.image = self.frames_marche_r[self.current_frame]
                        self.rotation()
                    else:
                        self.image = self.frames_marche_l[self.current_frame]
                        self.rotation()
                if self.angle == 180:
                    if self.vel.x < 0:
                        self.image = self.frames_marche_r[self.current_frame]
                        self.rotation()
                    else:
                        self.image = self.frames_marche_l[self.current_frame]
                        self.rotation()
                if self.angle == 270:
                    if self.vel.y > 0:
                        self.image = self.frames_marche_r[self.current_frame]
                        self.rotation()
                    else:
                        self.image = self.frames_marche_l[self.current_frame]
                        self.rotation()

        if self.saute:
            if self.direction == True:
                self.image = self.frames_saut_l[0]
            else:
                self.image = self.frames_saut_r[0]
            self.rotation()
            self.saute = False

        if not self.saute and not self.marche:
            if now - self.last_update > 350:
                self.last_update = now
                self.current_frame = (self.current_frame + 1) % len(self.frames_repos_r)
                if self.direction == True:
                    self.image = self.frames_repos_l[self.current_frame]
                else:
                    self.image = self.frames_repos_r[self.current_frame]
                self.rotation()


if __name__ == '__main__':
    vects = [[0, 1], [-1, 0], [-1, 0], [0, -1], [-1, 0]]
    for i in range(0, len(vects) - 1):
        if vects[i][0] == vects[i + 1][0]:
            vects[i][0] = vects[i][0] + vects[i + 1][0]
            j = i
    vects.pop(j + 1)
    print(vects)
