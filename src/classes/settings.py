# Mazeflip
# Alexis CHEVAL, Quentin AMYOT, Constance GANOT, Mathieu ROCANCOURT

import os
import pygame

PATH = os.getcwd()
DIMENSIONS_ECRAN = pygame.Rect((0, 0, 800, 800))
TAILLE_BLOC = 150
GRAVITE = pygame.Vector2((0, 0.3))


"""
if abs(self.coord_pixels()[0]-self.tupletocenter(self.pos_switch)) <= 0:
    if self.path_id < len(self.directvects)-1:
        self.path_id += 1
    if self.coord_pixels()[1] - self.pos_pixels[1] != 0:
        if self.path_id < len(self.directvects)-1:
            self.path_id += 1


            # Si on franchit une case
            if self.coord_tuple() != self.pos_switch:
                self.pos_switch = self.coord_tuple()
                print("Changement")
                # Si la case qu'on franchit est dans la liste du chemin autorisé on continue
                if list(self.coord_tuple()) in self.path:
                    # Si l'IA franchit le centre de la nouvelle case on incrémente
                    print("OK")
                # Sinon on recalcule
                else:
                    self.fildariane(self.coord_tuple())
                    #deplacement = self.directvects[self.path_id]
                    print("Recalcul")

    if not self.auSol:
        if self.coord_tuple() != self.pos_tuple:
            self.switch = True
            self.pos_tuple = self.coord_tuple()
            self.path_pos += 1

    if self.marche:
        if abs(self.coord_pixels()[0]-self.pixels_depart[0]) == TAILLE_BLOC:
            self.switch = True
            self.pos_tuple = self.coord_tuple()
            self.path_pos += 1
"""


"""
        # Au début, on génère un fil d'ariane
        if self.top_depart == False:
            self.top_depart = True
            self.pixels_depart = self.coord_pixels()
            self.tuple_depart = self.coord_tuple()
            self.fildariane(self.coord_tuple())

        # Si la case n'est pas dans le path, on recalcule
        #if list(self.coord_tuple()) not in self.path:
            #self.fildariane(self.coord_tuple())
        deplacement = self.directvects[self.path_pos]

        # Si on change de case on change de vecteur directeur
        if abs(self.coord_pixels()[0]-self.pixels_depart[0]) == TAILLE_BLOC:
            self.switch = True
            self.pos_tuple = self.coord_tuple()
            self.path_pos += 1

        if not self.auSol:
            if self.coord_tuple() != self.pos_tuple:
                    self.gap_saut += 1
                    self.switch = True
                    #self.pos_tuple = self.coord_tuple()
                    if self.directvects[self.path_pos][0] < 0:
                        self.path_pos += 1
                    else:
                        if abs(self.coord_pixels()[0]-self.pixels_depart[0]) != TAILLE_BLOC:
                            deplacement = self.directvects[self.path_pos-self.gap_saut]

        if self.auSol :
            self.gap_saut = 0
"""

"""
if not self.auSol:
    # Si on saute
    if self.directvects[self.path_pos][0] < 0:
        if self.coord_tuple() != self.pos_tuple:
            self.pos_tuple = self.coord_tuple()
            self.path_pos += 1
    # Si on tombe
    else:
        if self.coord_tuple() != self.pos_tuple:
            self.pos_tuple = self.coord_tuple()
            self.gap_saut += 1
# Si on est au sol
else:
    if abs(self.coord_pixels()[0]-self.pixels_depart[0]) == TAILLE_BLOC:
        self.pos_tuple = self.coord_tuple()
        self.path_pos += 1

print(self.gap_saut)

deplacement = self.directvects[self.path_pos]
        # Si la case n'est pas dans le path, on recalcule
        #if list(self.coord_tuple()) not in self.path:
            #self.fildariane(self.coord_tuple())




        # Si l'IA ne se déplace pas
        #if not self.marche or not self.auSol:
            #self.update_ia = pygame.time.get_ticks()
            # On récupère le chemin et les vecteurs directionnels
            #self.fildariane(self.coord_tuple())
            # On enregistre la position de départ
            #self.pos_switch = self.coord_pixels()[0]
        # Si elle se déplace
        #deplacement = self.directvects[0]


        # Si l'IA est bloquée en marche
        #if pygame.time.get_ticks() - self.update_ia >= 3000:
            #self.fildariane(self.coord_tuple())

        #print(abs(self.coord_pixels()[0] - self.pos_switch))
"""
