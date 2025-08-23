import random
from types import new_class
import math
import pygame as pg

print("wow such field")  # yes -L # inb0 this stays in the final version -L
# ah, yes, there's a call feature in code with me -L
# ok so we need to get a 2 scene / window -X
# i'm thinking pygame -L
#LGTM -X # lesbian gay tisexual mransgender -L
# looks hood to me -X

# Example file showing a basic pygame "game loop"

# CONSTANTS
# put constants here for the later simulation crap -X
e = 1.602176634e-19
k_e = 2e2#9
c = 25
#1px/0.1fm -l
#proton diameter: 8.4192 pixels
#electron diameter: doesnt exist, lets set it to like 2px idfk
print(e)


class Field(pg.sprite.Sprite):
    color = pg.Color(255, 255, 255)

    def __init__(self):
        pg.sprite.Sprite.__init__(self)
        self.draw()

    def update(self):
        pass

    def draw(self):
        pass

#TODO: NEED TO ANNIHILATE ELECTRON AND POSITRON

class Electron(Field): pass

class UpQuark(Field): pass

class DownQuark(Field): pass

class Neutrino(Field): pass

class Photon(Field): pass

def init(pygame):
    global pg, fields
    pg = pygame
    fields = set()
    for x in range(10):
        for y in range(10):
            fields.add(random.choice((
                    Electron,
                    UpQuark,
                    DownQuark,
                    #Positron,
                ))())

def update():
    for field in fields:
        field.update()
    for field in fields:
        field.draw()
