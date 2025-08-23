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

# pygame setup
pg.init()
screen = pg.display.set_mode((1200, 800))
clock = pg.time.Clock()
running = True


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

fields = set()
for x in range(10):
    for y in range(10):
        fields.add(random.choice((
                Electron,
                UpQuark,
                DownQuark,
                #Positron,
            )))

while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False

    # fill the screen with a color to wipe away anything from last frame
    screen.fill("black")

    # RENDER YOUR GAME HERE
    #i forgot how to draw a circle -l
    # i found it in the docs but youre already writing it lol -X
    #we should probably make a particle class -l
    # i dont remember how classes even work in python (pyoth -l) but yeah i agree -X
    #also i wonder if the call feature of code with me would be doable for you -l
    #hmm idk -X. I can audiorelay the call receiving sound to my phone but ill have to use the webcam mic which is scary cuz it can pick up the stuff others say around me -x
    #oh god lack of soft wrap -l i have now enabled soft wrap -l
    #its still not working on my end but IDGAF -X
    # lets do the class stuff like now -X lemme pull up the docs on that -l
    # meanwhile im reading wikipedia on how the fundamental force of electromangetism works -X
    #then i think i can start with the electromagnetic force, it should be fairly simple to implement -X
    #I think that QCD is gonna be a huge pain and we wont be able to simulate it properly but we can do a strange version of the strong force if needed -X
    # you do the class stuff, i do the force stuff. Plan? -X sounds like a plan worthy of athena -l
    # sounds like a plan worthy of plan -X lmfao -l
    #pygame.draw.circle(screen, "white", (100, 100), 20, 20)
    for field in fields:
        field.update()
    for field in fields:
        field.draw()

    # flip() the display to put your work on screen
    pg.display.flip()

    clock.tick(60)  # limits FPS to 60

pg.quit()
