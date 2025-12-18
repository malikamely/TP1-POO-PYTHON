from cercle import Cercle
from math import pi

c = Cercle(3)

print(c.perimetre)  # 2πr
print(c.surface)    # πr²

print("-" * 30)

try:
    c.rayon = -5
except ValueError as e:
    print("Erreur capturée :", e)

print("-" * 30)

# Test de l'agrandissement
c.agrandir(50)  # +50 %
print("Nouveau rayon :", c.rayon)
print("Nouveau périmètre :", c.perimetre)
print("Nouvelle surface :", c.surface)
