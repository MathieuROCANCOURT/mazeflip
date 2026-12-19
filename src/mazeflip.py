# Mazeflip V.1
# Alexis CHEVAL, Quentin AMYOT, Constance GANOT, Mathieu ROCANCOURT

import sys
import os

# importation des classes

classes = os.path.abspath(os.path.join(os.path.dirname(__file__), 'classes'))
sys.path.insert(0, classes)

from main import *
jeu = Mazeflip()
