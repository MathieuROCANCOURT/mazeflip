# Mazeflip V.1
# Alexis CHEVAL, Quentin AMYOT, Constance GANOT, Mathieu ROCANCOURT

import sys
import os

from classes.main import Mazeflip

# importation des classes

classes = os.path.abspath(os.path.join(os.path.dirname(__file__), 'classes'))
sys.path.insert(0, classes)

jeu = Mazeflip()
jeu.ecran_start()
