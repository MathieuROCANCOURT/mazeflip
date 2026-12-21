# Mazeflip
# Alexis CHEVAL, Quentin AMYOT, Constance GANOT, Mathieu ROCANCOURT

import random
from classes.settings import TAILLE_BLOC

"""Annulation du mode aléatoire du labyrinthe 0:hexadécimal"""
random.seed(0)


class Grille(object):
    """Génère le labyrinthe de n lignes et m colonnes sous forme de matrice n x p"""

    def __init__(self, lignes, colonnes):
        self.lignes = lignes
        self.colonnes = colonnes
        self.maze = []
        self.generer()
        self.murs()
        self.entree()
        self.sortie()

    def generer(self):
        """Génère l'intérieur du labyrinthe"""
        mx = (self.lignes - 2);
        my = (self.colonnes - 2)  # largeur et hauteur du labyrinthe
        self.maze = [[0 for x in range(mx)] for y in range(my)]
        dx = [0, 1, 0, -1];
        dy = [-1, 0, 1, 0]  # 4 directions
        color = [(0, 0, 0), (255, 255, 255)]
        # on commence le labyrinthe d'une cellule au hasard
        stack = [(random.randint(0, mx - 1), random.randint(0, my - 1))]

        while len(stack) > 0:
            (cx, cy) = stack[-1]
            self.maze[cy][cx] = 1
            # trouve une cellule à ajouter
            nlst = []  # liste des cellules voisines
            for i in range(4):
                nx = cx + dx[i];
                ny = cy + dy[i]
                if nx >= 0 and nx < mx and ny >= 0 and ny < my:
                    if self.maze[ny][nx] == 0:
                        ctr = 0
                        for j in range(4):
                            ex = nx + dx[j];
                            ey = ny + dy[j]
                            if ex >= 0 and ex < mx and ey >= 0 and ey < my:
                                if self.maze[ey][ex] == 1: ctr += 1
                        if ctr == 1: nlst.append(i)
            # si 1 voisin ou plus disponibles alors selection puis déplacement
            if len(nlst) > 0:
                ir = nlst[random.randint(0, len(nlst) - 1)]
                cx += dx[ir];
                cy += dy[ir]
                stack.append((cx, cy))
            else:
                stack.pop()

    def murs(self):
        """Génère les murs du labyrinthe"""
        for colonne in self.maze:
            colonne.insert(0, 4)
            colonne.append(4)

        self.maze.append([4] * self.lignes)
        self.maze.insert(0, [4] * self.lignes)

    def matrice(self):
        """Retourne la matrice du labyrinthe"""
        return self.maze

    def matrice_discrete(self):
        """Retourne la matrice discrète du labyrinthe pour l'IA"""
        matrice_discrete = self.maze
        return matrice_discrete

    def lignes(self):
        """Retourne le nombre de lignes du labyrinthe"""
        return int(len(self.maze))

    def colonnes(self):
        """Retourne le nombre de colonnes du labyrinthe"""
        return int(len(self.maze[0]))

    def entree(self):
        """Définit une case d'entrée au labyrinthe"""
        i = 0
        while i == 0:
            ligne = random.randint(1, self.lignes - 1)
            colonne = random.randint(1, self.colonnes - 1)
            if self.maze[ligne][colonne] == 1 and self.maze[ligne + 1][colonne] == 0:
                i = self.maze[ligne][colonne]
        self.maze[ligne][colonne] = 2

    def sortie(self):
        """Définit une case de sortie au labyrinthe"""
        i = 0
        while i == 0:
            ligne = random.randint(1, self.lignes - 1)
            colonne = random.randint(1, self.colonnes - 1)
            if self.maze[ligne][colonne] == 1:
                i = self.maze[ligne][colonne]
        self.maze[ligne][colonne] = 3

    def vide(self):
        """Retourne la position du centre de la case d'entrée du labyrinthe"""
        for i in range(len(self.maze)):
            for j in range(len(self.maze)):
                if self.maze[i][j] == 2:
                    return [(j + 1) * TAILLE_BLOC - 75, (i + 1) * TAILLE_BLOC - 75]

    def coord_murs(self):
        """Retourne les coordonnées de tous les murs du labyrinthe"""
        walls = []
        compteur_l = 0
        for ligne in self.maze:
            compteur_l += 1
            compteur_c = 0
            for j in ligne:
                compteur_c += 1
                if j == 0 or j == 4: walls.append((compteur_l - 1, compteur_c - 1))
        return walls

    def coord_entree(self):
        """Retourne le tuple de la case d'entrée du labyrinthe"""
        entree = ()
        compteur_l = 0
        for ligne in self.maze:
            compteur_l += 1
            compteur_c = 0
            for j in ligne:
                compteur_c += 1
                if self.maze[compteur_l - 1][compteur_c - 1] == 2:
                    entree = entree + (compteur_l - 1,)
                    entree = entree + (compteur_c - 1,)
        return entree

    def coord_sortie(self):
        """Retourne le tuple de la case de sortie du labyrinthe"""
        sortie = ()
        compteur_l = 0
        for ligne in self.maze:
            compteur_l += 1
            compteur_c = 0
            for j in ligne:
                compteur_c += 1
                if self.maze[compteur_l - 1][compteur_c - 1] == 3:
                    sortie = sortie + (compteur_l - 1,)
                    sortie = sortie + (compteur_c - 1,)
        return sortie


if __name__ == '__main__':
    jeu = Grille(6, 6)
    matrice = jeu.matrice()
    print(matrice)
