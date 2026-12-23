# Mazeflip
# Alexis CHEVAL, Quentin AMYOT, Constance GANOT, Mathieu ROCANCOURT

import pygame

from classes.settings import PATH

vec = pygame.math.Vector2


class Joueur(pygame.sprite.Sprite):
    """Sprite et comportement du joueur"""

    def __init__(self, platforms, platforms_fin, pos, perso, *groups):
        super().__init__(*groups)

        # Attributs généraux

        self.vel = pygame.Vector2((0, 0))  # Vecteur positionnel
        self.perso = perso  # 0 fille 1 garçon
        self.fin = False  # Si True, le jeu est fini
        self.angle = 0  # Angle de départ
        self.pos = pos  # Position de départ du joueur
        self.marche = False  # Si le joueur marche
        self.saute = False  # Si le joueur saute
        self.auSol = False  # Si le joueur est au sol
        self.direction = False  # Direction du joueur (False = droite, True = Gauche)
        self.vitesse = 4  # Vitesse du joueur
        self.force_saut = 10  # Force du saut

        # Attributs graphiques
        self.platforms = platforms  # Groupe de sprites des plateformes
        self.platforms_fin = platforms_fin  # Groupe de sprites des plateformes
        self.spritesheet = pygame.image.load(
            PATH + "/pictures/spritesheet.png").convert_alpha()  # Importation de la spritesheet
        self.load_images()  # Charge les images des spritesheets dans des tableaux
        self.current_frame = 0  # Frame en cours
        self.last_update = 0  # Decompte des ticks
        self.image = self.frames_repos_r[0]  # Sprite du joueur
        self.rect = self.image.get_rect(center=self.pos)  # Rectangle contenant le sprite du joueur

    def anglej(self, angle):
        """Mutateur d'angle"""
        self.angle = angle

    def finj(self):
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

        # Frames de repos
        self.frames_repos_r = [self.get_image(self.perso * 21, 84, 21, 21),
                               self.get_image(self.perso * 21, 105, 21, 21)]
        self.frames_repos_l = []
        for frame in self.frames_repos_r:
            frame.set_colorkey((0, 0, 0))
            self.frames_repos_l.append(pygame.transform.flip(frame, True, False))

        # Frames de marche
        self.frames_marche_r = [self.get_image(self.perso * 21, 0, 21, 21), self.get_image(self.perso * 21, 21, 21, 21)]
        self.frames_marche_l = []
        for frame in self.frames_marche_r:
            frame.set_colorkey((0, 0, 0))
            self.frames_marche_l.append(pygame.transform.flip(frame, True, False))

        # Frames de saut
        self.frames_saut_r = [self.get_image(self.perso * 21, 42, 21, 21), self.get_image(self.perso * 21, 63, 21, 21)]
        self.frames_saut_l = []
        for frame in self.frames_saut_r:
            frame.set_colorkey((0, 0, 0))
            self.frames_saut_l.append(pygame.transform.flip(frame, True, False))

    def update(self):
        """Mise à jour de l'état du sprite du joueur"""
        self.collide_fin(self.platforms_fin)  # On détecte la collision avec le bloc de fin
        self.animation()  # On anime le joueur

        # Evenements de déplacement
        pressed = pygame.key.get_pressed()
        haut = pressed[pygame.K_UP]
        gauche = pressed[pygame.K_LEFT]
        droite = pressed[pygame.K_RIGHT]

        if haut:
            # Saut seulement si au sol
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
            # if self.vel.y > 50: self.vel.y = 50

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

    def rotation(self):
        """Rotation des sprites du joueur selon l'angle"""
        if self.angle == 90:
            self.image = pygame.transform.rotate(self.image, 90)
        elif self.angle == 180:
            self.image = pygame.transform.rotate(self.image, 180)
        elif self.angle == 270:
            self.image = pygame.transform.rotate(self.image, 270)

    def animation(self):
        """Animation du joueur"""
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
